n = int(input())
val = n
i = 2
deg = False
while (not deg and i < val):
    deg = True
    val = n
    while(val > 1):
        if (val % i):
            deg = False
            i+=1
            break
        val /= i
if(deg):
    print("YES")
else:
    print("NO")