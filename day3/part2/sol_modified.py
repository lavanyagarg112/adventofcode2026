grid = open("/Users/lavanya/Documents/adventofcode2026/day3/part2/input.txt").read().split()
trees = {(r, c) for r, row in enumerate(grid)
         for c, ch in enumerate(row) if ch == "#"}
order = sorted(trees)
 
count = 0
for i, A in enumerate(order):
    for B in order[i + 1:]:
        dr, dc = B[0] - A[0], B[1] - A[1]
        if dc <= 0:
            continue
        C = (A[0] + dc, A[1] - dr)
        D = (B[0] + dc, B[1] - dr)
        if C in trees and D in trees:
            count += 1
print(count)