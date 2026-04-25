def f(a, p):
    if a <= 10 or p > 4:
        return p == 2 or p == 4
    else:
        if p % 2 != 0:
            return f(a - 4, p + 1) or f(a - 6, p + 1) or f(a // 2, p + 1)
        else:
            return f(a - 4, p + 1) and f(a - 6, p + 1) and f(a // 2, p + 1)
for s in range(11, 1_000):
    if f(s, 0):
        print(s)