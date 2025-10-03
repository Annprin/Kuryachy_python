from decimal import Decimal, getcontext
import numpy as np

s = input()
A = float(s)
s = input()
E = int(s)

getcontext().prec = 2000
N = 1000

# Предварительный расчет констант
A_decimal = Decimal(A)
A_squared = A_decimal ** 2
A_over_200 = Decimal(A / 200)

# Вычисление p
p = Decimal(0)
for i in range(N):
    p += Decimal(1) / Decimal(16) ** i * (Decimal(4) / (Decimal(8) * i + Decimal(1)) - 
                                            Decimal(2) / (Decimal(8) * i + Decimal(4)) - 
                                            Decimal(1) / (Decimal(8) * i + Decimal(5)) - 
                                            Decimal(1) / (Decimal(8) * i + Decimal(6)))

# Вычисление с и c
s = Decimal(0)
c = Decimal(0)
f_c = 1
f_s = 1
for i in range(N):
    c += Decimal((-1) ** i) * A_squared ** i / Decimal(f_c)
    f_c *= (2 * (i + 1)) * (2 * (i + 1) - 1)
    s += Decimal((-1) ** i) * A_squared ** i * A_decimal / Decimal(f_s)
    f_s *= (2 * (i + 1)) * (2 * (i + 1) + 1)

# Вычисление res
res = s / c

# Округление до E значащих цифр
order_of_magnitude = int(Decimal(res).log10().to_integral_value())
res = res.quantize(Decimal("1E-%d" % (order_of_magnitude - (E - 1))))

print(res)