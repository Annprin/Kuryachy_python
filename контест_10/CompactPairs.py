import string

class Pairs():
    __slots__ = tuple(string.ascii_letters)
    def __init__(self, N):
        self.N = N
        for i in self.__slots__:
            ind = (N - 1) % 52 + 1
            self.__setattr__(i, ind)
            N += 1
    
    def __str__(self):
        return ' '.join(sorted(self.__slots__, key=lambda x: self.__getattribute__(x)))