
fh = open("/Users/lavanya/Documents/adventofcode2026/day2/part1/input.txt", "r")
lines = fh.readlines()
fh.close()

program = lines[0].rstrip("\n")
pattern = "roygbv"
p_i = 0
i = 0

if pattern[p_i] == program[i]:
    i += 1
p_i += 1

res = 0

while True:
    if pattern[p_i] == program[i]:
        res += 1
        i += 1
        if i == len(program):
            break
    else:
        res += 1
    p_i += 1
    if p_i == len(pattern):
        p_i = 0


print(res)