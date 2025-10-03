from itertools import cycle
from math import ceil, floor
from fractions import Fraction

class Sausage:
    Nf = 12
    No = 2
    def __init__(self, f = 'pork!', n = Fraction(1)):
        self.f = f
        self.n = Fraction(n)
        if self.n < 0:
            self.n = Fraction(0)

    def __bool__(self):
        ans = False
        if abs(self) > 0:
            ans = True
        return ans

    def __mul__(self, val):
        return Sausage(self.f, (self.n*val))
    def __truediv__(self, val):
        return Sausage(self.f, (self.n/val))
    __rmul__ = __mul__
    def __add__(self, other):
        return Sausage(self.f, self.n + other.n)
    def __sub__(self, other):
        return Sausage(self.f, self.n - other.n)
    def __abs__(self):
        return self.n
    def __str__(self):
        res = ''
        countf = floor(self.n * 12)
        nb = ceil(self.n) if ceil(self.n) else 1
        for i in range(nb):
            count = 0
            res += '/'
            while(count < countf and count < 12):
                res += '-'
                count += 1
            countf -= count
            if count == 12:
                res += '\\'
            else:
                res += '|'
        res += '\n'

        for j in range(3):
            countf = floor(self.n * 12)
            for i in range(nb):
                count = 0
                iterf = cycle(self.f)
                res += '|'
                while(count < countf and count < 12):
                    res += next(iterf)
                    count += 1
                countf -= count
                res += '|'
            res += '\n'

        countf = floor(self.n * 12)
        for i in range(nb):
            count = 0
            res += '\\'
            while(count < countf and count < 12):
                res += '-'
                count += 1
            countf -= count
            if count == 12:
                res += '/'
            else:
                res += '|'
        return res