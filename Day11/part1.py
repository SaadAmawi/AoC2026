with open('inpute.txt','r') as f:
    inp = [line.split('=')[1].strip() for line in f.read().splitlines()]

og = 2026
def extractNum(st):
    num = ''
    prev = 0
    first = True
    for idx,letter in enumerate(st):
        if letter.isnumeric():
            if first:
                prev = idx-1
                first = False
            num+=letter
    if prev >= 0 and st[prev]=='-':
        return -1*int(num)
    return int(num)

for line in inp:
    if 'if' not in line:
        nm = extractNum(line)
        if 'acc +' in line:
            og += nm
        if '- acc' in line:
            og = nm-og
    else:
        arth,cond = line.split('if')
        conditionalNum = extractNum(cond)
        arthNum = extractNum(arth)
        if 'acc +' in line:
            if '<' in cond:
                if og < conditionalNum:
                    og += arthNum
            if '>' in cond:
                if og>conditionalNum:
                    og+=arthNum
        if '- acc' in line:
            if '<' in cond:
                if og < conditionalNum:
                    og = arthNum - og
            if '>' in cond:
                if og>conditionalNum:
                    og = arthNum - og

# print(inp)
print(og)