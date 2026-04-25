def f(a, p):
    if a >= 125 or p > 4:
        return p == 2 or p ==4
    else:
        if p % 2 == 1:
            return f(a + 2, p + 1) or f(a + 4, p + 1) or f(a * 2, p + 1)
        else:
            return f(a + 2, p + 1) and f(a + 4, p + 1) and f(a * 2, p + 1)
for s in range(1, 125):
    if f(s, 0):
        print(s)