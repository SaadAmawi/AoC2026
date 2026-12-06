from collections import Counter

import heapq

with open('day2.txt','r') as f:
    inp = f.read()
print(type(inp))
colors = {'r':1,'o':2,'y':3,'g':4,'b':5,'v':6}
inp_count = Counter(inp)
curr = 'r'
res= 0
dst = 0
while inp_count:
    maxi = 0
    furthest = ''
    for color in inp_count:
        if colors[curr]<colors[color]:
            length = colors[color]-colors[curr]
            if length > maxi:
                maxi = length
                furthest = color
        elif curr == color:
            maxi = 6
            furthest = color
        else:
            length = 6-colors[curr] + colors[color]
            if length > maxi:
                maxi = length
                furthest = color
    curr = furthest
    dst += maxi
    inp_count[furthest]-=1
    if inp_count[furthest]==0:
        del inp_count[furthest]
        
print(dst)
