from collections import Counter
with open('day1.txt','r') as f:
    # inp = Counter(int(line)for line in f.read().split('\n'))
    inp={}
    for line in f.read().split('\n'):
        num=int(line)
        inp[num]=inp.get(num,0)+1
sorted_inp = dict(sorted(inp.items(), key=lambda item:item[1],reverse=False))

print(sorted_inp)
res=1
c=0
for num in sorted_inp.keys():
    c+=1
    res*=num
    print(num)
    if c==3:
        break

print(res)
