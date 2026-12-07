import sympy

fh = open("/Users/lavanya/Documents/adventofcode2026/day7/part2/input.txt", "r")
# fh = open("/Users/lavanya/Documents/adventofcode2026/day7/part2/sample_input.txt", "r")
lines = fh.readlines()
fh.close()

BETWEEN_INST = 0
FROM_INST = 1
POSITION_INST = 2

instructions = {}
target = "X"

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
    else:
        parts = l.split(" is at ")
        loc = parts[0]
        coords = parts[1].split(",")
        xcoord = int(coords[0])
        ycoord = int(coords[1])
        if loc not in instructions:
            instructions[loc] = set()
        instructions[loc].add((POSITION_INST, xcoord, ycoord))

# guided from here

unknowns = {}

for loc in instructions:
    unknowns[loc] = (sympy.Symbol(loc + "_x"), sympy.Symbol(loc + "_y"))

equations = []

for loc in instructions:
    lx, ly = unknowns[loc]
    for inst in instructions[loc]:
        if inst[0] == POSITION_INST:
            equations.append(lx - inst[1])
            equations.append(ly - inst[2])
        elif inst[0] == FROM_INST:
            ox, oy = unknowns[inst[3]]
            equations.append(lx - ox - inst[1])
            equations.append(ly - oy - inst[2])
        else:
            ax, ay = unknowns[inst[1]]
            bx, by = unknowns[inst[2]]
            equations.append(2 * lx - ax - bx)
            equations.append(2 * ly - ay - by)

all_unknowns = []
for loc in unknowns:
    all_unknowns.append(unknowns[loc][0])
    all_unknowns.append(unknowns[loc][1])

solution_set = sympy.linsolve(equations, all_unknowns)
solution = list(solution_set)[0]

x_index = all_unknowns.index(unknowns[target][0])
y_index = all_unknowns.index(unknowns[target][1])
print(solution[x_index], solution[y_index])