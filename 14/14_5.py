def f(n):
    s = ''
    while n:
        s = str(n % 9) + s
        n //= 9
    return s
arr = []
for x in range(1, 3001):
    n = 9 ** 150 + 9 ** 30 - x
    n9 = f(n)
    if n9.count('0') == 122:
        arr.append(x)
print(min(arr))