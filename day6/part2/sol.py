import math
from collections import deque

fh = open("/Users/lavanya/Documents/adventofcode2026/day6/part2/input.txt", "r")
# fh = open("/Users/lavanya/Documents/adventofcode2026/day6/part2/sample_input.txt", "r")
lines = fh.readlines()
fh.close()

graph = {}
numbers = set()

# actual
constraints = {"1": (47, 30), "2": (29,59), "3": (56,35)}

# sample
# constraints = {"1": (11, 20), "2": (10,22), "3": (12,20)}

# target_id = "7" # sample
target_id = "2026" # actual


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

# print(graph["1"], graph["2"], graph["3"])
corners = set()

for node in graph:
    if len(graph[node]) == 2:
        corners.add(node)

visited = set()



length = int(math.sqrt(len(numbers)))

matrix = []
curr_corner = corners.pop()

node = curr_corner

first_row = [node]
visited.add(node)
for col in range(length - 1):
    for n in graph[node]:
        if n not in visited and len(graph[n]) < 4:
            node = n 
            break 
    first_row.append(node)
    visited.add(node)

matrix.append(first_row)

# had to take help
# idea: after row 1, the botton row is just based on whichever is left in the neighbours of the above node
for r in range(1, length):
    row = []
    for c in range(length):
        prev = matrix[r-1][c]
        for n in graph[prev]:
            if n not in visited:
                row.append(n)
                visited.add(n)
                break 
    matrix.append(row)

# we want to find the orientation of the matrix where
# row is inc/ dec
# AND col is inc/dec

# we just need to know if the coordinate system x-> row or x->col?

coordinates = []
row_map_x = {}
col_map_y = {}

row_map_y = {}
col_map_x = {}

for r in range(length):
    for c in range(length):
        if matrix[r][c] in constraints:
            xcoord = constraints[matrix[r][c]][0]
            ycoord = constraints[matrix[r][c]][1]
            row_map_x[r] = xcoord
            row_map_y[r] = ycoord

            col_map_x[c] = xcoord
            col_map_y[c] = ycoord
        else:
            row.append([None, None])
    coordinates.append(row)

inc_row_map_x = sorted(row_map_x, key=lambda x: row_map_x[x])
dec_row_map_x = sorted(row_map_x, key=lambda x: row_map_x[x], reverse=True)
inc_col_map_y = sorted(col_map_y, key=lambda x: col_map_y[x])
dec_col_map_y = sorted(col_map_y, key=lambda x: col_map_y[x], reverse=True)

# inc_row_map_y = sorted(row_map_y, key=lambda x: row_map_y[x])
# dec_row_map_y = sorted(row_map_y, key=lambda x: row_map_y[x], reverse=True)
# inc_col_map_x = sorted(col_map_x, key=lambda x: col_map_x[x])
# dec_col_map_x = sorted(col_map_x, key=lambda x: row_map_x[x], reverse=True)

row_map = row_map_y
col_map = col_map_x
if (sorted(row_map_x) == inc_row_map_x or sorted(row_map_x) == dec_row_map_x) and (sorted(col_map_y) == inc_col_map_y or sorted(col_map_y) == dec_col_map_y):
    row_map = row_map_x
    col_map = col_map_y

row_dir = 1
col_dir = 1
if sorted(row_map) == sorted(row_map, key=lambda x: row_map[x], reverse=True):
    row_dir = -1
if sorted(col_map) == sorted(col_map, key=lambda x: col_map[x], reverse=True):
    col_dir = -1

# print(row_map, row_dir)
# print(col_map, col_dir)



coordinates = []
target_r = 0
target_c = 0
for r in range(length):
    row = []
    for c in range(length):
        row.append([])
        if matrix[r][c] == target_id:
            target_r = r
            target_c = c
    coordinates.append(row)



first_r = row_map[min(row_map)] - (row_dir * min(row_map))
first_c = col_map[min(col_map)] - (col_dir * min(col_map))
targetcoord_r = first_r + (row_dir * target_r)
targetcoord_c = first_c + (col_dir * target_c)
print(targetcoord_r, targetcoord_c)

