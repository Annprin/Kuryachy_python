distance = []
while(s:=input()):
    if(s == '.'):
        break
    l = s.split()
    distance.append((float(l[0]), float(l[1]), float(l[2]), l[3]))
n = len(distance)
d = {}
for i, vali in enumerate(distance):
    for j in range(i+1, n):
        x = vali[0] - distance[j][0]
        y = vali[1] - distance[j][1]
        z = vali[2] - distance[j][2]
        dist = x * x + y * y + z * z
        d[dist] = (vali[3], distance[j][3])
if n > 1:
    res = max(d.items(), key = lambda val: val[0])[1]
    print(min(res), max(res))