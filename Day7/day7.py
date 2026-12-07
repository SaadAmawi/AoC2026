with open('input.txt','r') as f:
    lines = f.read().splitlines()


inp = []
for line in lines:
    for i in range(len(line)):
        if line[i] == ' ':
            inp.append([line[:i],line[i+1:]])
            break

def extractNums(string):
    strs = ''
    for letter in string:
        if not letter.isalpha() and letter != ' ':
            strs+=letter
    if strs:
        strs = strs.split(',')
        res = []
        for x in strs:
            res.append(int(x))
        return res


from collections import defaultdict
print(inp)
locations = defaultdict(list)

for line in inp:
    if 'is at' in line[1]:
        locations[line[0]]=(extractNums(line[1]))

while 'SHOVEL' not in locations:
    for line in inp:
        if 'from' in line[1]:
            from_node = ''
            for j in range(len(line[1])-1,-1,-1):
                if line[1][j]==' ':
                    from_node = line[1][j+1:]
                    break
            if from_node in locations:
                distanceDiff = extractNums(line[1])
                originalNodeLocation = locations[from_node]
                locations[line[0]]=[originalNodeLocation[0]+distanceDiff[0],originalNodeLocation[1]+distanceDiff[1]]
        if 'between' in line[1]:
            nodes = line[1].split('between')[1].strip().split('and')
            for i in range(len(nodes)):
                nodes[i]=nodes[i].strip()
            if nodes[0] in locations and nodes[1] in locations:
                first_location = locations[nodes[0]]
                second_location = locations[nodes[1]]
                if first_location!=[] and second_location!=[]:
                    locations[line[0]]=[(first_location[0]+second_location[0])//2,(first_location[1]+second_location[1])//2]
                  
    
        

    

print('SHOVEL IS AT: ',locations['SHOVEL'])



