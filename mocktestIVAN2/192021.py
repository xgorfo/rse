'''def f(a, b, p):
    if a + b >= 223 or p > 2:
        return p == 2
    else:
        if p % 2 != 0:
            return f(a + 1, b, p + 1) or f(a, b + 1, p + 1) or f(a * 2, b, p + 1) or f(a, b * 2, p + 1)
        else:
            return f(a + 1, b, p + 1) or f(a, b + 1, p + 1) or f(a * 2, b, p + 1) or f(a, b * 2, p + 1)
for s in range(1, 206):
    if f(17, s, 0):
        print(s)'''
def f(a, b, p):
    if a + b >= 223 or p > 4:
        return p == 2
    else:
        if p % 2 != 0:
            return f(a + 1, b, p + 1) or f(a, b + 1, p + 1) or f(a * 2, b, p + 1) or f(a, b * 2, p + 1)
        else:
            return f(a + 1, b, p + 1) and f(a, b + 1, p + 1) and f(a * 2, b, p + 1) and f(a, b * 2, p + 1)
for s in range(1, 206):
    if f(17, s, 0):
        print(s)