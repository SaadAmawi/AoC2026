import math
with open('input.txt','r') as f:
    lines = f.read().splitlines()
    inp = lines[0].split(':')[1].strip()
    start = int(lines[1].split(':')[1].strip())
    pass_len = int(lines[2].split(':')[1].strip())
start += 100000000000000
curr = inp

x = 0
z = 0
print(inp,start,pass_len)
a,b = 1,1
c = 2 * (len(inp) - (start+pass_len))
z = (-b+math.sqrt(b**2-4*a*c))/(2*a)

z=math.ceil(z)



res = []
def findSource(position):
    while position > len(inp):
        Step = math.ceil((-1 + math.sqrt(1 + 8 * (position - 5))) / 2)
        lengthOfStr =  len(inp) + Step * (Step + 1) // 2
        distance = lengthOfStr-position
        position = Step + distance
    return position

while len(res)<pass_len:
    for j in range(start,start+pass_len):
            res.append(inp[findSource(j)-1])

        
print(''.join(res))