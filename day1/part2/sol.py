
fh = open("/Users/lavanya/Documents/adventofcode2026/day1/part1/input.txt", "r")
# fh = open("/Users/lavanya/Documents/adventofcode2026/day1/part2/sample_input.txt")
lines = fh.readlines()
fh.close()

freq_map = {}
for item in lines:
    i = item.rstrip("\n")
    if i not in freq_map:
        freq_map[i] = 0
    freq_map[i] += 1

print(freq_map)

res = sorted(freq_map, key=lambda x: freq_map[x])
num1 = int(res[0])
num2 = int(res[1])
num3 = int(res[2])
ans = num1 * num2 * num3
print(ans)