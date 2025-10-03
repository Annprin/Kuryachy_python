md = {}
while(c:=input()):
    l = c.split(' ', 1)
    if(l[0] == 'class'):
        l = l[1].split(')')[0]
        l = l.split('(')
        clname = l[0]
        md[clname] = clname + '_'
        if len(l) > 1:
            clparent = l[1].split(', ')
            s = ''
            for i in clparent:
                s += i + '_'
            md[clname] = s

for i in md.items():
    print(i)