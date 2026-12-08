import math
with open('inpute.txt','r') as f:
    lines = f.read().splitlines()
    inp = lines[0].split(':')[1].strip()
    start = int(lines[1].split(':')[1].strip())
    pass_len = int(lines[2].split(':')[1].strip())
# start += 100000000000000
inp = 'abcde'
curr = inp
i = 5
z = 0
a,b = 1,1
c = 2 * (len(inp) - (start+pass_len))
z = (-b+math.sqrt(b**2-4*a*c))/(2*a)
print(math.ceil(z))



t=0
while len(curr)<= start+pass_len:
    if t ==0:
        curr+=curr[t]
    else:
        new=curr[t:t+t+1]
        reversed(new)
        
        curr += new[::-1]
    t+=1
    print(len(curr))


print(curr[start-1:pass_len+(start-1)])
print(curr)