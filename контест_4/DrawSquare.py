def draw(w, h, n, sym, display):
    for i in range(n):
        for j in range(n):
            display[h + i][w + j] = sym

def squares(w, h, *arg):
    display = [['.' for i in range(w)] for j in range(h)]

    for i in arg:
        draw(*i, display=display)

    for i in display:
        for j in i:
            print(j, end='')
        print()