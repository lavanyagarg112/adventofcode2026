import math
from collections import deque

fh = open("/Users/lavanya/Documents/adventofcode2026/day6/part1/input.txt", "r")
# fh = open("/Users/lavanya/Documents/adventofcode2026/day6/part1/sample_input.txt", "r")
lines = fh.readlines()
fh.close()

graph = {}
numbers = set()

for line in lines:
    l = line.rstrip("\n").split("-")
    node1 = l[0]
    if node1 not in graph:
        graph[node1] = set()
    rightnodes = l[1].split(",")

    numbers.add(node1)
    for n in rightnodes:
        graph[node1].add(n)
        if n not in graph:
            graph[n] = set()
        graph[n].add(node1)
        numbers.add(n)

# print(graph)

corners = set()
for node in graph:
    if len(graph[node]) == 2:
        corners.add(node)
# print(corners)

assert len(corners) == 4

# minimum distance between corners = length, breadth
# but a rectangle cant have a middle.. so a square?

length = int(math.sqrt(len(numbers)))

# print(len(numbers))
# the actual input is 1681 numbers i.e. 41 by 41
# middle number is the one at +20 rows + 20 cols from a corner
# corner means only connected to two

mid_row = mid_col = length//2 
hops = mid_row + mid_col

mid = None

queue = deque()
visited = set()
for c in corners:
    queue.append((c, 0))

while queue:
    node, hop = queue.popleft()
    if node in visited:
        # a middle node will only be in the freq map
        continue 
    visited.add(node)
    if hop == hops:
        mid = node
        break

    for n in graph[node]:
        queue.append((n, hop + 1))

print(mid)