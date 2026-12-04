fh = open("/Users/lavanya/Documents/adventofcode2026/day4/part2/input.txt", "r")
# fh = open("/Users/lavanya/Documents/adventofcode2026/day4/part2/sample_input.txt", "r")
lines = fh.readlines()
fh.close()

result = 0
final_line = ""
for line in lines:
    l = line.rstrip("\n")
    final_line += l

l = final_line
for seq_length in range(1, len(l) + 1):
    parts = []
    for i in range(0, len(l), seq_length):
        parts.append(l[i:i+seq_length])
    # print(parts)
    ind = len(max(parts, key=len))
    stop = False
    # print(ind)
    for i in range(ind):
        letter = None
        for p in parts:
            if i >= len(p):
                continue 
            if letter == None:
                if p[i] != "?":
                    letter = p[i]
            else:
                if p[i] != "?" and p[i] != letter:
                    stop = True
                    break
        if stop == True:
            break
    else:
        break
result = seq_length
print(result)