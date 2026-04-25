def f(a, p):
    if a >= 43 or p > 4:
        return p == 2
    else:
        if p % 2 != 0:
            return f(a + 1, p + 1) or f(a + 2, p + 1) or f(a * 2, p + 1)
        else:
            return f(a + 1, p + 1) and f(a + 2, p + 1) and f(a * 2, p + 1)
for s in range(1, 43):
    if f(s, 0):
        print(s)