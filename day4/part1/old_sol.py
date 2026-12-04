
fh = open("/Users/lavanya/Documents/adventofcode2026/day4/part1/input.txt", "r")
# fh = open("/Users/lavanya/Documents/adventofcode2026/day4/part1/sample_input.txt", "r")
lines = fh.readlines()
fh.close()

def get_repeating_seq(l):
    # without q mark
    result = 0
    first = l[0]
    ind = l.find(first, 1)
    if ind == -1:
        result += len(l)
    else:
        while True:
            i = 0
            repeat = 0
            j = ind
            while i < ind and j < len(l):
                if l[i] != l[j]:
                    ind = l.find(first, j + 1)
                    break
                j += 1
                i += 1
                repeat += 1
            else:
                if ind == -1:
                    result += len(l)
                else:
                    result += ind
                break
    print(l, result)
    return result

result = 0
for line in lines:
    l = line.rstrip("\n")
    if "?" in l:
        c = 0
        alphanum = set()
        questions = []
        for i, ch in enumerate(l):
            if ch == "?":
                c += 1
                questions.append(i)
            else:
                alphanum.add(ch)
        if len(alphanum) <= 1:
            result += 1
        else:
            for seq_length in range(1, len(l) + 1):
                if seq_length == len(l):
                    result += len(l)
                    break
                parts = []
                for i in range(0, len(l), seq_length):
                    parts.append(l[i:i+seq_length])
                ind = len(max(parts, key=len))
                stop = False
                for i in range(ind):
                    letter = None
                    for p in parts:
                        if i >= len(p):
                            continue 
                        if letter == None:
                            if letter != "?":
                                letter = p[i]
                        else:
                            if p[i] != "?" and p[i] != letter:
                                stop = True
                                break
                    if stop == True:
                        break
                else:
                    break
            else:
                result += seq_length
                break

        print(l, result)
    else:
        result += get_repeating_seq(l)


print(result)