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

inp = inp[::-1]
valid = set({2026})

for line in inp:
    new_valid = set()
    if 'if' not in line:
        nm = extractNum(line)
        if 'acc +' in line:
            for num in valid:
                new_valid.add(num-nm)
        if '- acc' in line:
            for num in valid:
                new_valid.add(nm-num)
    else:
        arth,cond = line.split('if')
        conditionalNum = extractNum(cond)
        arthNum = extractNum(arth)
        if 'acc +' in line:
            for num in valid:
                if '<' in cond:
                    if num >= conditionalNum:
                       new_valid.add(num)
                    if num-arthNum < conditionalNum:
                        new_valid.add(num-arthNum)
                if '>' in cond:
                    if num <= conditionalNum:
                       new_valid.add(num)
                    if num-arthNum > conditionalNum:
                        new_valid.add(num-arthNum)
                    
        if '- acc' in line:
            for num in valid:
                if '<' in cond:
                    if num >= conditionalNum:
                       new_valid.add(num)
                    if arthNum-num < conditionalNum:
                        new_valid.add(arthNum-num)
                if '>' in cond:
                    if num <= conditionalNum:
                       new_valid.add(num)
                    if arthNum-num > conditionalNum:
                        new_valid.add(arthNum-num)
    valid = new_valid


print(len(valid))