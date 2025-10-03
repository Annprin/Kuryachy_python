import math as m

seq = set(eval(input()))
sqr = set()
N = max(seq)
for i in range(1, int(m.sqrt(N)) + 1):
    sqr1 = i * i
    for j in range(i, int(m.sqrt(N - sqr1)) + 1):
        sqr2 = j * j
        for k in range(j, int(m.sqrt(N - sqr1 - sqr2)) + 1):
            sqr.add(sqr1 + sqr2 + k * k)
count = 0
for i in seq:
    if i in sqr:
        count += 1
print(count)