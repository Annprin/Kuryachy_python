dict = {}
count = 0
list = []
while s:=input():
    slist = s.split()
    for i in slist:
        list.append(i)
for i, val in enumerate(list[:-1:]):
    if val + " " + list[i+1] not in dict:
        count += 1
        dict[val + " " + list[i+1]] = True
        dict[list[i+1] + " " + val] = True
print(count)