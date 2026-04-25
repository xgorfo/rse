def f(n):
    s = ''
    while n:
        s = str(n % 9) + s
        n //= 9
    return s
arr = []
for x in range(1, 1000):
    n = 9**1942 + 9 * 6**971 + 214 - x
    n9 = f(n)
    if (n9.count('8') - n9.count('2')) == 471:
        arr.append(x)
print(min(arr))
