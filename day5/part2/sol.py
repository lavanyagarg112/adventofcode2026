fh = open("/Users/lavanya/Documents/adventofcode2026/day5/part2/input.txt", "r")
# fh = open("/Users/lavanya/Documents/adventofcode2026/day5/part2/sample_input.txt", "r")
lines = fh.readlines()
fh.close()

line = lines[0].rstrip("\n")
instructions = line.split()

buttons = []
initial_buttons = []

def process_buttons(num, button):
    inst = button[0]
    if inst == "*":
        return num * button[1]
    if inst == "/":
        return num//button[1] 
    if inst == "->":
        return int(str(num).replace(str(button[1][0]), str(button[1][1])))   
    if inst == "oct":
        oct_str = oct(num)[2:]
        return int(oct_str)
    if inst == "bksp":
        if num < 10:
            return 0 
        return num//10
    return (num * 10) + button[1]

for word in instructions:
    inst = word.strip("[]")
    if inst.startswith("*"):
        buttons.append(("*", int(inst[1:])))
    elif inst.startswith("/"):
        buttons.append(("/", int(inst[1:])))
    elif "->" in inst:
        parts = inst.split("->")
        num1 = int(parts[0])
        num2 = int(parts[1])
        buttons.append(("->", (num1, num2)))
        if num1 == 0:
            initial_buttons.append(("->", (num1, num2)))
    elif inst == "oct":
        buttons.append(("oct",))
    elif inst == "bksp":
        buttons.append(("bksp",))
    else:
        buttons.append(("+", int(inst)))
        initial_buttons.append(("+", int(inst)))

# since initial is 0, *, /, octal, bksp are useless. transform is counted only if 0 -> ..

res = set()
visited = set()

# def dfs(curr):
#     if curr in visited:
#         return 
#     visited.add(curr)
#     print(sum(res))
#     for j in buttons:
#         nextcurr = process_buttons(curr, j)
#         if nextcurr > 9999: 
#             continue
#         res.add(nextcurr)
#         dfs(nextcurr)

# just have to change from recursive to iterative version cause call stack

stack = [0]

while stack:
    curr = stack.pop()
    if curr in visited: # since we have already gone through all buttons for this
        continue 
    visited.add(curr)
    for j in buttons:
        nextcurr = process_buttons(curr, j)
        if nextcurr > 9999:
            continue 
        res.add(nextcurr)
        stack.append(nextcurr)
        

print(sum(res))


