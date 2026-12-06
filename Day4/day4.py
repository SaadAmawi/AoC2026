from collections import defaultdict
with open('day4.txt','r') as f:
    inp = ""
    for word in f.read().splitlines():
        inp += word

inp = [list(inp)]

res = 0



for word in inp:
    count_q = 0
    LEN = len(inp)
    letters = defaultdict(list)
    for i in range(len(word)):
        if word[i]=='?':
            count_q +=1
        if word[i]!='?':
            letters[word[i]].append(i)
    if len(letters)==1 or not letters:
        if not letters:
            res += 1
        else:
            res += (len(letters))
    else:        
        
        l = len(letters)
        while l <= len(word):
            Correct = True
            for letter,index in letters.items():
                for idx in index:
                    if idx+l < len(word):
                        for i in range(idx+l,len(word),l):
                            if word[i]!=letter and word[i]!='?' or word[i]!=letter and word[i]!='?':
                                Correct=False
                    elif idx-l >= 0:
                        for i in range(idx,-1,-l):
                            if word[i]!=letter and word[i]!='?' or word[i]!=letter and word[i]!='?':
                                Correct=False
                    else:
                        continue
                    if not Correct:
                        break
                if not Correct:
                    break
            
            if Correct:
                res += l
                break
            l+=1
print(res)


            
                
            


    
