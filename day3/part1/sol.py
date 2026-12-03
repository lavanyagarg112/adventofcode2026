
# fh = open("/Users/lavanya/Documents/adventofcode2026/day3/part1/input.txt", "r")
fh = open("/Users/lavanya/Documents/adventofcode2026/day3/part1/sample_input.txt", "r")
lines = fh.readlines()
fh.close()

'''
if a row or column has < one hash then it can be ignored
bruteforce: for each row, check every other row, number of squares = num of hash that overlap - 1
'''

matrix = []
for line in lines:
    l = line.rstrip("\n")
    matrix.append(list(l))

rows = len(matrix)
cols = len(matrix[0])

positions = []

for r in range(rows):
    pos = []
    for c in range(cols):
        if matrix[r][c] == "#":
            pos.append(c)
    positions.append(pos)

# print(positions)

res = 0
for r in range(rows):
    top = positions[r]
    for i in range(len(top)):
        left = top[i]
        for j in range(i + 1, len(top)):
            right = top[j]
            diff = right - left
            if r + diff >= rows:
                break
            bottom = positions[r + diff]
            if left in bottom and right in bottom:
                # print(left, right, bottom)
                res += 1

print(res)
