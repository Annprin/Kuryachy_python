def divdigit(N):
    val = str(N)
    count = 0
    for i in val:
        if (int(i) and N % int(i) == 0):
            count += 1
    return count
