def f(a, p):
    if a <= 15 or p > 4:
        return p == 2 or p == 4
    else:
        if p % 2 != 0:
            return f(a - 3, p + 1) or f(a - 8, p + 1) or f(a // 3, p + 1)
        else:
            return f(a - 3, p + 1) and f(a - 8, p + 1) and f(a // 3, p + 1)
for s in range(16, 100):
    if f(s, 0):
        print(s)