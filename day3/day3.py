from collections import defaultdict
with open('day3.txt','r') as f:
    inp =  [list(line) for line in f.read().split('\n')]

print(inp)
rows = len(inp)
cols = len(inp[0])
row_tags=set()
col_tags = set()
tags=[]
mp = defaultdict(list)
for r in range(rows):
    for c in range(cols):
        if inp[r][c]=="#":
            mp[r].append(c)
            row_tags.add(r)
            col_tags.add(c)
            tags.append([r,c])
#   dfcvwerf werf zsz
res = set()
for tag in tags:
    curr_row,curr_col = tag
    print(curr_row,curr_col)
    tags_in_row = mp[curr_row]
    for col in tags_in_row:
        dcol = col-curr_col
        bottom_row = curr_row+dcol
        if col <= curr_col:
            # print("SKPPING",curr_row,curr_row+diff_row,curr_col,curr_col+diff_col,col)
            continue
        elif bottom_row<rows and inp[curr_row][col]=='#' and inp[bottom_row][curr_col]=='#' and inp[bottom_row][col]=="#":
            # print("ADDING",col,[curr_row,curr_col],[col,curr_col],[curr_row,col],[col,col])
            res.add(((curr_row,curr_col),(bottom_row,curr_col),(curr_row,col),(bottom_row,col)))
        else:
            print(col)
print(len(res))