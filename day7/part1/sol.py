fh = open("/Users/lavanya/Documents/adventofcode2026/day7/part1/input.txt", "r")
# fh = open("/Users/lavanya/Documents/adventofcode2026/day7/part1/sample_input.txt", "r")
lines = fh.readlines()
fh.close()

BETWEEN_INST = 0
FROM_INST = 1
POSITION_INST = 2

instructions = {}
target = "SHOVEL"

for line in lines:
    l = line.rstrip("\n")
    if "is between" in l:
        parts = l.split(" is between ")
        loc = parts[0]
        bet = parts[1].split(" and ")
        instructions[loc] = (BETWEEN_INST, bet[0], bet[1])
    elif "from" in l:
        parts = l.split(" is ")
        loc = parts[0]
        others = parts[1].split(" from ")
        coords = others[0].split(",")
        from_loc = others[1]
        xcoord = int(coords[0])
        ycoord = int(coords[1])
        instructions[loc] = (FROM_INST, xcoord, ycoord, from_loc)
    else:
        parts = l.split(" is at ")
        loc = parts[0]
        coords = parts[1].split(",")
        xcoord = int(coords[0])
        ycoord = int(coords[1])
        instructions[loc] = (POSITION_INST, xcoord, ycoord)

memo = {}


def dfs(node):
    if node in memo:
        return memo[node]
    
    inst = instructions[node]
    if inst[0] == BETWEEN_INST:
        coord1 = dfs(inst[1])
        coord2 = dfs(inst[2])
        ans = ((coord1[0] + coord2[0])/2, (coord1[1] + coord2[1])/2)
        memo[node] = ans
        return ans
    if inst[0] == FROM_INST:
        coord = dfs(inst[3])
        ans = (inst[1] + coord[0], inst[2] + coord[1])
        memo[node] = ans
        return ans

    ans = (inst[1], inst[2])
    memo[node] = ans 
    return ans

print(dfs(target))
    