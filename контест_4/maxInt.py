first = True
vals = []
while(s := input()):
    l = s.split()
    for i in l:
        if i.isdecimal() or i[0] == '-' and i[1:].isdecimal():
            vals.append(int(i))
if vals:
    print(max(vals))
else:
    print(0)