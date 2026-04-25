def f(a, b, last):
    if a > b or a == 28: return 0
    if a == b: return 1
    res = 0
    if last != 1:
        res += f(a + 3, b, 1)
    if last != 2:
        res += f(a + 1, b, 2)
    if last != 3:
        res += f(a * 2, b, 3)
    return res
print(f(6,160, 0))