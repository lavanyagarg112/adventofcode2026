# fh = open("/Users/lavanya/Documents/adventofcode2026/day7/part2/input.txt", "r")
fh = open("/Users/lavanya/Documents/adventofcode2026/day7/part2/sample_input.txt", "r")
lines = fh.readlines()
fh.close()

BETWEEN_INST = 0
FROM_INST = 1
POSITION_INST = 2
RIGHT_EDGE_INST = 3
LEFT_EDGE_INST = 4

instructions = {}
target = "A"

for line in lines:
    l = line.rstrip("\n")
    if "is between" in l:
        parts = l.split(" is between ")
        loc = parts[0]
        bet = parts[1].split(" and ")
        if loc not in instructions:
            instructions[loc] = set()
        if bet[0] not in instructions:
            instructions[bet[0]] = set()
        if bet[1] not in instructions:
            instructions[bet[1]] = set()
        instructions[loc].add((BETWEEN_INST, bet[0], bet[1]))
        instructions[bet[0]].add((LEFT_EDGE_INST, loc, bet[1]))
        instructions[bet[1]].add((RIGHT_EDGE_INST, bet[0], loc))
    elif "from" in l:
        parts = l.split(" is ")
        loc = parts[0]
        others = parts[1].split(" from ")
        coords = others[0].split(",")
        from_loc = others[1]
        xcoord = int(coords[0])
        ycoord = int(coords[1])
        if loc not in instructions:
            instructions[loc] = set()
        if from_loc not in instructions:
            instructions[from_loc] = set()
        instructions[loc].add((FROM_INST, xcoord, ycoord, from_loc))
        instructions[from_loc].add((FROM_INST, -1 * xcoord, -1 * ycoord, loc))
    else:
        parts = l.split(" is at ")
        loc = parts[0]
        coords = parts[1].split(",")
        xcoord = int(coords[0])
        ycoord = int(coords[1])
        if loc not in instructions:
            instructions[loc] = set()
        instructions[loc].add((POSITION_INST, xcoord, ycoord))


for l in instructions:
    position = instructions[l]
    for inst in instructions[l]:
        if inst[0] == POSITION_INST:
            position = set()
            position.add((POSITION_INST, inst[1], inst[2]))
            break
    instructions[l] = position


print(instructions)
memo = {}
NOT_PRESENT = "NONE"


def dfs(node, visited):
    if node in memo:
        return memo[node]
    
    if node not in instructions:
        return NOT_PRESENT
    all_inst = instructions[node]
    for inst in all_inst:
        if inst[0] == BETWEEN_INST:
            if inst[1] in visited or inst[2] in visited:
                continue
            visited.add(node)
            coord1 = dfs(inst[1], visited)
            visited.remove(node)
            if coord1 == NOT_PRESENT or coord1 == None:
                continue
            visited.add(node)
            coord2 = dfs(inst[2], visited)
            visited.remove(node)
            if coord2 == NOT_PRESENT or coord2 == None:
                continue
            ans = ((coord1[0] + coord2[0])/2, (coord1[1] + coord2[1])/2)
            memo[node] = ans
            return ans
        if inst[0] == FROM_INST:
            if inst[3] in visited:
                continue
            visited.add(node)
            coord = dfs(inst[3], visited)
            visited.remove(node)
            if coord == NOT_PRESENT or coord == None:
                continue
            ans = (inst[1] + coord[0], inst[2] + coord[1])
            memo[node] = ans
            return ans
        if inst[0] == LEFT_EDGE_INST:
            if inst[1] in visited or inst[2] in visited:
                continue
            visited.add(node)
            coord1 = dfs(inst[1], visited)
            visited.remove(node)
            if coord1 == NOT_PRESENT or coord1 == None:
                continue 
            visited.add(node)
            coord2 = dfs(inst[2], visited)
            visited.remove(node)
            if coord2 == NOT_PRESENT or coord2 == None:
                continue
            ans = (coord1[0] - (coord2[0] - coord1[0]), coord1[1] - (coord2[1] - coord1[1]))
            memo[node] = ans 
            return ans
        if inst[0] == RIGHT_EDGE_INST:
            if inst[1] in visited or inst[2] in visited:
                continue
            visited.add(node)
            coord1 = dfs(inst[1], visited)
            visited.remove(node)
            if coord1 == NOT_PRESENT or coord1 == None:
                continue 
            visited.add(node)
            coord2 = dfs(inst[2], visited)
            visited.remove(node)
            if coord2 == NOT_PRESENT or coord2 == None:
                continue
            ans = (coord2[0] + (coord2[0] - coord1[0]), coord2[1] + (coord2[1] - coord1[1]))
            memo[node] = ans 
            return ans
        ans = (inst[1], inst[2])
        memo[node] = ans 
        return ans

print(dfs(target, set()))
