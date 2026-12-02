
fh = open("/Users/lavanya/Documents/adventofcode2026/day2/part2/input.txt", "r")
lines = fh.readlines()
fh.close()

program = lines[0].rstrip("\n")

freq_map = {}
for p in program:
    if p not in freq_map:
        freq_map[p] = 0
    freq_map[p] += 1

rearranged = ""
reprogram = "rvbgyo" #trick: fixed way to reprogram!
for ch in reprogram:
    if ch not in freq_map:
        continue
    rearranged += (ch * freq_map[ch])

program = rearranged

# print(program)

pattern = "roygbv"
p_i = 1
i = 0

res = 0

while True:
    if pattern[p_i] == program[i]:
        res += 1
        # print(pattern[p_i], res)
        i += 1
        if i == len(program):
            break
    else:
        res += 1
    p_i += 1
    if p_i == len(pattern):
        p_i = 0


print(res)