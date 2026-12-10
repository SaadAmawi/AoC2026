with open('input.txt','r') as f:
    inp = []
    for line in f.read().split('\n\n'):
        new = [list(ln) for ln in line.splitlines()]
        inp.append(new)

# print(inp)

from collections import deque
import math
def bfs(grid,rows,cols):
    steps = 0
    while q:
        lenq= len(q)

        for _ in range(lenq):
            x,y = q.popleft()
            for dy,dx in directions:
                xx,yy = dx+x,dy+y
                if min(xx,yy)>=0 and xx < rows and yy <cols and (xx,yy) not in seen and (grid[xx][yy]=='.'or grid[xx][yy]=='S'):
                    if grid[xx][yy]=='S':
                        return steps+1
                    q.append((xx,yy))
                    seen.add((xx,yy))
                    grid[xx][yy]='#'
        steps+=1
    return steps
res = []
directions = ((1,0),(0,1),(-1,0),(0,-1))
for region in inp:
    print(region)
    q = deque()
    seen = set()
    rows = len(region)
    cols = len(region[0])
    steps = 0
    for r in range(rows):
        for c in range(cols):
            if region[r][c]=='@':
                q.append((r,c))
                seen.add((r,c))
                steps += bfs(region,rows,cols)
    res.append(steps)

print(math.prod(res))


