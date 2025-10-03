count = [[0 for j in range(100)] for i in range(100)]
while (val := input()):
    i, j = eval(val)
    count[i - 1][j - 1] += 1
for i, e_i in enumerate(count):
    for j, e_j in enumerate(e_i):
        while e_j:
            print(i + 1, j + 1, sep=', ')
            e_j -= 1