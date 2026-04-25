def f(n):
    s = ''
    while n:
        s = str(n % 5) + s
        n //= 5
    return s
arr = []
mx = -10000000
for x in range(2, 2026):
    n = 5**2025 + 5**200 - x
    n5 = f(n)
    if n5.count('4') > mx:
        mx = n5.count('4')
        arr.append(x)
print(max(arr))