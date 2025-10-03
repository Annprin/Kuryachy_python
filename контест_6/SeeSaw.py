from itertools import zip_longest, tee

def seesaw(sequence):
    # print(list(sequence))
    see, saw = tee(sequence)
    see = filter(lambda x: not(x % 2), list(see))
    saw = filter(lambda x: x % 2, list(saw))
    for i in zip_longest(see, saw):
        if i[0] is not None:
            yield i[0]
        if i[1] is not None:
            yield i[1]