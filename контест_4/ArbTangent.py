from decimal import Decimal, getcontext

s = input()
A = float(s)
s = input()
E = int(s)
getcontext().prec = 1002
p = Decimal(0.0)
N = 500
for i in range(1000):
    p += Decimal(16) ** (-i) * (4 * Decimal(8 * i + 1)**(-1) - 
                                             (Decimal(4 * i + 2))**(-1) - 
                                             (Decimal(8 * i + 5)**(-1)) - 
                                             (Decimal(8 * i + 6))**(-1))
s = Decimal(0.0)
f_s = 1
A = Decimal(A) / 200 * p
c = Decimal(0.0)
f_c = 1
one = -1
for i in range(N):
    c += Decimal(one * f_c)**(-1) * A ** (2*i)
    f_c*=(2*(i+1))*(2*(i+1)-1)
    s += Decimal(one * f_s)**(-1) * A ** (2*i+1)
    f_s*=(2*(i+1))*(2*(i+1)+1)
    one *= -1
getcontext().prec = E
res = s / c
print(res)