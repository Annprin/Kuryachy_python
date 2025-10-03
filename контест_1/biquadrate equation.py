from math import *

ans = []
a, b, c = eval(input())
if a==0 and b==0 and c==0:
    ans.append(-1)
elif a==0 and b==0:
    ans.append(0)
elif a==0:
    if c==0:
        ans.append(0)
    else:
        sqr_x = -c/b
        if sqr_x > 0:
            x1 = sqrt(sqr_x)
            ans.append(x1)
            x2 = -sqrt(sqr_x)
            ans.append(x2)
        else:
            ans.append(0)
else:
    d = b ** 2 - 4 * a * c
    if d>0:
        t1 = (-b + sqrt(d)) / (2 * a)
        t2 = (-b - sqrt(d)) / (2 * a)
        if t1 > 0:
            x1 = sqrt(t1)
            ans.append(x1)
            x2 = -sqrt(t1)
            ans.append(x2)
        elif t1 == 0:
            ans.append(0)
        if t2 > 0:
            x1 = sqrt(t2)
            ans.append(x1)
            x2 = -sqrt(t2)
            ans.append(x2)
        elif t2 == 0:
            ans.append(0)
    elif d==0:
        t = -b / (2 * a)
        if t > 0:
            x1 = sqrt(t)
            ans.append(x1)
            x2 = -sqrt(t)
            ans.append(x2)
        elif t==0:
            ans.append(0)
    else:
        ans.append(0)
if (len(ans) == 0):
    ans.append(0)
ans.sort()
for i in ans:
    print(i, end=" ")