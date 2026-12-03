
fh = open("/Users/lavanya/Documents/adventofcode2026/day3/part2/input.txt", "r")
# fh = open("/Users/lavanya/Documents/adventofcode2026/day3/part2/sample_input.txt", "r")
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
        else:
            pos.append(-1)
    positions.append(pos)

# print(positions)

res = 0
for r in range(rows):
    top = positions[r]
    for i in range(len(top)):
        left = top[i]
        if left == -1:
            continue
        for nr in range(r, rows):
            for c in range(i + 1, len(positions[nr])):
                right = positions[nr][c]
                if right == -1:
                    continue
                if r == nr:
                    diff = c - i
                    if r + diff >= rows:
                        break
                    bottom = positions[r + diff]
                    if left in bottom and right in bottom:
                        # print(left, right, bottom)
                        res += 1
                else:
                    diff = c - i + nr - r
                    bottom_right = (nr + c - i, c - (nr - r))
                    bottom_left = (bottom_right[0] - (nr - r), bottom_right[1] - (c - i))
                    if bottom_right[0] < 0 or bottom_right[0] >= len(positions) or bottom_left[0] < 0 or bottom_left[0] >= len(positions):
                        continue
                    if bottom_right[1] < 0 or bottom_right[1] >= cols or bottom_left[1] < 0 or bottom_left[1] >= cols:
                        continue
                    if bottom_right[1] in positions[bottom_right[0]] and bottom_left[1] in positions[bottom_left[0]]:
                        # print("left top:", r, i)
                        # print("right top:", nr, c)
                        # print("left bottom:", bottom_left[0], bottom_left[1])
                        # print("right bottom:", bottom_right[0], bottom_right[1])
                        res += 1

print(res)
