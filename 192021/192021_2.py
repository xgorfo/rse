'''
#19
def f(a, p):
    if a <= 21 or p > 2:
        return p == 2
    else:
        if p % 2 != 0:
            return f(a - 3, p + 1) or f(a - 7, p + 1) or f(a // 4, p + 1)
        else:
            return f(a - 3, p + 1) and f(a - 7, p + 1) and f(a // 4, p + 1)
for s in range(22, 1000):
    if f(s, 0):
        print(s)'''
'''
#20
def f(a, p):
    if a <= 21 or p > 3:
        return p == 3
    else:
        if p % 2 == 0:
            return f(a - 3, p + 1) or f(a - 7, p + 1) or f(a // 4, p + 1)
        else:
            return f(a - 3, p + 1) and f(a - 7, p + 1) and f(a // 4, p + 1)
for s in range(22, 1000):
    if f(s, 0):
        print(s)'''
def f(a, p):
    if a <= 21 or p > 4:
        return p == 2 or p == 4
    else:
        if p % 2 != 0:
            return f(a - 3, p + 1) or f(a - 7, p + 1) or f(a // 4, p + 1)
        else:
            return f(a - 3, p + 1) and f(a - 7, p + 1) and f(a // 4, p + 1)
for s in range(22, 1000):
    if f(s, 0):
        print(s)