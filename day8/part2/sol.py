import math

fh = open("/Users/lavanya/Documents/adventofcode2026/day8/part2/input.txt", "r")
# fh = open("/Users/lavanya/Documents/adventofcode2026/day8/part2/sample_input.txt", "r")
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
        pass_start = int(l[1]) + 100000000000000
    else:
        pass_length = int(l[1])

assert seed != None
assert pass_start != None 
assert pass_length != None

SEED_LENGTH = len(seed)

def T(n):
    return (n * (n+1))//2

memo = {}
def get_ind(x):
    if x in memo:
        # not used
        return memo[x]
    orig = x
    while x > SEED_LENGTH:
        
        # step = (math.isqrt(1 + 8*(x - SEED_LENGTH)) - 1)//2
        # # just sqrt can lead to off by one errors after 10^14
        # # T(step - 1) < x - SEED_LENGTH < T(step)
        # if T(step) < x - SEED_LENGTH:
        #     step += 1
        step = math.ceil((math.sqrt(1 + 8 * (x - SEED_LENGTH)) - 1)/2)

        # offset, after prev step
        k = x - SEED_LENGTH - T(step - 1)

        # step n is n, n+1, n+2 , ... 2n - 1
        # since we write in reverse order, instead of +, we do -:
        x = (2 * step) - k
    memo[orig] = x 
    return x

password = ""
for i in range(pass_start, pass_start + pass_length):
    ind = get_ind(i)
    password += seed[ind - 1]

print(password)