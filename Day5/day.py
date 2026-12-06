from collections import deque,defaultdict
with open('day5.txt','r') as f:
    inp = [word[1:-1] for word in f.read().split(' ')]


q = deque()
seen = set()
sums = set()


oct_available=False
bksp = False

hmap = defaultdict(list)

for input in inp:
    if len(input)==1:
        hmap['nums'].append(int(input))
    elif len(input)==2:
        if input[0]=='*':
            hmap['prods'].append(int(input[1:]))
        elif input[0]=='/':
            hmap['divs'].append(int(input[1:]))
    elif '->' in input:
        dash = input.index('-')
        hmap['transforms'].append([int(input[:dash]),int(input[dash+2:])])
    elif input=='oct':
        oct_available = True
    elif input == 'bksp':
        bksp = True

def replace(n,trans):
    str_n=list(str(n))
    frm = str(trans[0])
    to = str(trans[1])
    
    for i in range(len(str_n)):
        if str_n[i] == frm:
            str_n[i]=to
    return int("".join(str_n))

def delete(n):
    return n//10

result = set()
seen.add(0)
q.append(0)
seen.add(0)
operation = 0

while q:
    for i in range(len(q)):
        curr = q.popleft()
        if curr > 9999:
            continue

        for num in hmap['nums']:
            added = str(curr)+str(num)
            if int(added) not in seen and len(added)<=4:
                q.append(int(added))
                seen.add(int(added))

        #case for multiply
        if curr != 0:
            for num in hmap['prods']:
                prod = num*curr
                if prod not in seen and prod <=9999:
                    q.append(prod)
                    seen.add(prod)

            #case for divison
            for num in hmap['divs']:
                div = curr//num
                if curr>=num and div not in seen:

                    q.append(div)
                    seen.add(div)

        #case for transform
        for trans in hmap['transforms']:
            if str(trans[0]) in str(curr):
                re = replace(curr,trans)
                if re not in seen:
                    q.append(re)
                    seen.add(re)


        #case for oct
        if curr >= 8 and oct_available:
            octal = int(format(curr,'o'))
            if octal<=9999 and octal not in seen:
                q.append(octal)
                seen.add(octal)

        #case for bksp
        bkspd = delete(curr)
        if curr > 9 and bksp and bkspd not in seen:
            q.append(bkspd)
            seen.add(bkspd)
    
    operation += 1


res = 0
for num in seen:
    res += num
print(res)







    
