n = int(input())

d = {}

for i in range(0, n):
    artists = list(input().split())
    for j in range(0, len(artists)):
        art = artists[j]
        if(not art in d):
            d[art] = [0]*11
        d[art][0] += 1
        d[art][j+1] += 1

l = list(d.items())
l.sort(key=(lambda x:x[1]))

tie = True

if(len(l)>1):
    for i in range(0, 11):
        if(l[-1][1][i] != l[-2][1][i]):
            tie = False
            break
else:
    tie = False

if(tie):
    print("tie")
else:
    print(l[-1][0])