maxx, maxy, maxz = 0, 0, 0
minx, miny, minz =0, 0, 0
first = True
count = 0
while(val := input()):
    x, y, z = eval(val)
    count += 1
    if first:
        maxx, maxy, maxz = x, y, z
        minx, miny, minz = x, y, z
        first = False
    else:
        if (x < minx):
            minx = x
        if (y < miny):
            miny = y
        if (z < minz):
            minz = z
        if (x > maxx):
            maxx = x
        if (y > maxy):
            maxy = y
        if (z > maxz):
            maxz = z
if count == 1:
    print(0)
else:
    l = maxx - minx
    w = maxy - miny
    h = maxz - minz
    print(l * w * h)