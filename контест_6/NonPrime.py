def iscomplex(val):
    if val == 1:
        return True
    for i in range(2, int(val ** 0.5) + 1):
        if not(val % i):
            return True
    return False

def nonprime(n = 0):
    val = n + 1
    while 1:
        if iscomplex(val):
            yield val
        val += 1