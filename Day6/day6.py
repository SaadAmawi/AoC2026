from collections import defaultdict
with open('day6.txt','r') as f:
    inp = defaultdict(list)
    for line in f.read().splitlines():
        line = line.split('-')
        num = int(line[0])
        for n in line[1].split(','):
            inp[num].append(int(n))
            inp[int(n)].append(num)

# print(inp)
start = 0
from collections import deque
q = deque()
seen = set()
print(inp[30])
for point,connections in inp.items():
    if len(connections)==2:
        q.append(point)
        seen.add(point)

while q:
    if len(q)==1:
        print(q)
        break
    LENQ = len(q)
    for i in range(LENQ):
        curr = q.popleft()
        adj = inp[curr]

        for neighbor in adj:
            if neighbor == curr or neighbor in seen:
                continue
            q.append(neighbor)
            seen.add(neighbor)


# print(start)
# def dfs(curr,length,seen):
#     print("curr=",curr)
#     if curr in seen:
#         return 0
    
#     seen.append(curr)
#     for connection in inp[curr]:

#         if len(inp[connection])>3 or connection in seen:
#             continue
#         if len(inp[connection])==2 and connection not in seen:
#             print(f"HAHA FOUND END LIKE A RETARD CURR={curr}, CONNECTION = {connection}")
#             length+= 1 
#             seen.append(connection)
#             return 1 + length
#         length = 1 + dfs(connection,length,seen)
#     return length

# seen = []
# seen.append(start)
# Length = dfs(inp[start][0],1,seen)//2
# print("SEEN=",seen)
# print("LENGTH =",Length)
# middle = seen[Length]
# print(middle)
# seenHeight = set()
# final = 0
# def dfsFindMiddle(curr,height,seen):
#     global final
#     if height == Length:
#         final = curr
#         return
#     for connection in inp[curr]:
#         if len(inp[connection])==4 and connection not in seen:
#             seen.add(connection)
#             dfsFindMiddle(connection,height+1,seen)
#     return

# dfsFindMiddle(middle,0,seenHeight)
# print(final)







    