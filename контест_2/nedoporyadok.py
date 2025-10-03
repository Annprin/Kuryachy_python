arr = []
count = 0
while(True):
    s = input()
    if not s:
        break
    k = eval(s)
    count += 1
    arr.append(k)
    if count == len(k):
        break
N = len(arr)
for i in range(N):
    l = []
    for j in range(i + 1):
        l.append(arr[i][j])
    for j in range(i)[::-1]:
        l.append(arr[j][i])
    print(",".join(str(x) for x in l))