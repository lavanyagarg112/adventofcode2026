fh = open("/Users/lavanya/Documents/adventofcode2026/day8/part1/input.txt", "r")
# fh = open("/Users/lavanya/Documents/adventofcode2026/day8/part1/sample_input.txt", "r")
lines = fh.readlines()
fh.close()

seed = None
pass_start = None 
pass_length = None 

for line in lines:
    l = line.rstrip("\n").split(": ")
    if l[0].startswith("Seed"):
        seed = l[1]
    elif l[0].startswith("Password start"):
        pass_start = int(l[1])
    else:
        pass_length = int(l[1])

assert seed != None
assert pass_start != None 
assert pass_length != None

seed_length = pass_start + pass_length
curr_length = len(seed)
new_seed = seed
step = 1

while len(new_seed) < seed_length:
    start = step - 1
    additional = new_seed[start:start + step][::-1]
    new_seed += additional
    step += 1

result = new_seed[pass_start - 1: pass_start - 1 + pass_length]
print(result)