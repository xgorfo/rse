'''def f(a, b, p):
    if a + b >= 150 or p > 2:
        return p == 2
    else:
        if p % 2 != 0:
            return f(a + 2, b, p + 1) or f(a, b + 2, p + 1) or f(a * 2, b, p + 1) or f(a, b * 2, p + 1) or f(a + 4, b, p + 1) or f(a, b + 4, p + 1)
        else:
            return f(a + 2, b, p + 1) and f(a, b + 2, p + 1) and f(a * 2, b, p + 1) and f(a, b * 2, p + 1) and f(a + 4, b, p + 1) and f(a, b + 4, p + 1)
for s in range(1, 115):
    if f(35, s, 0):
        print(s)'''
"""def f(a, b, p):
    if a + b >= 150 or p > 3:
        return p == 3
    else:
        if p % 2 == 0:
            return f(a + 2, b, p + 1) or f(a, b + 2, p + 1) or f(a * 2, b, p + 1) or f(a, b * 2, p + 1) or f(a + 4, b, p + 1) or f(a, b + 4, p + 1)
        else:
            return f(a + 2, b, p + 1) and f(a, b + 2, p + 1) and f(a * 2, b, p + 1) and f(a, b * 2, p + 1) and f(a + 4, b, p + 1) and f(a, b + 4, p + 1)
for s in range(1, 115):
    if f(s, 35, 0):
        print(s)"""
def f(a, b, p):
    if a + b >= 150 or p > 2 or p > 4:
        return p == 2 or p == 4
    else:
        if p % 2 != 0:
            return f(a + 2, b, p + 1) or f(a, b + 2, p + 1) or f(a * 2, b, p + 1) or f(a, b * 2, p + 1) or f(a + 4, b, p + 1) or f(a, b + 4, p + 1)
        else:
            return f(a + 2, b, p + 1) and f(a, b + 2, p + 1) and f(a * 2, b, p + 1) and f(a, b * 2, p + 1) and f(a + 4, b, p + 1) and f(a, b + 4, p + 1)
for s in range(1, 115):
    if f(35, s, 0):
        print(s)