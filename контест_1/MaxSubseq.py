first = True
count, max_count = 1, 1
last = 0
while (val := int(input())):
    if (not first) and last <= val:
        count += 1
    else:
        if(count > max_count):
            max_count = count
        count = 1
    first = False
    last = val
if(count > max_count):
    max_count = count
print(max_count)