from collections import defaultdict

dictCard = defaultdict(lambda: set())
dictPoke = defaultdict(lambda: set())
dictRes = defaultdict(lambda: [])
while(s:=input()):
    l = s.split(" / ")
    if l[0].isnumeric():
        dictCard[l[0]].add(l[1])
    else:
        dictPoke[l[0]].add(l[1])

max = 0
for i, poke in dictPoke.items():
    allpoke = set()
    for j in poke:
        allpoke |= dictCard[j]
    n = len(allpoke)
    if(n > max):
        max = n
    dictRes[n].append(i)

ans = dictRes[max]
sortAns = sorted(ans)
for i in sortAns:
    print(i)