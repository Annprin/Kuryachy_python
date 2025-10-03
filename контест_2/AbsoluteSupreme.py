res = []
vals = []
while (val := input()):
    x, y, z= eval(val)
    vals.append([x, y, z])

while vals:
    min = []
    ind = 0
    for id, i in enumerate(vals):
        min = i.copy()
        min.sort()
        ind = id
        for j in vals[id + 1:]:
            ch = j.copy()
            ch.sort()
            if(ch!=min and ch[0] >= min[0] and ch[1] >= min[1] and ch[2] >= min[2]):
                break
        else:
            break
    res.append(vals.pop(ind))
for i in res:
    print(i[0], i[1], i[2], sep=", ")