def prime(n):
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True
def has35(n):
    a = str(n)
    return '5' in a and '3' in a
def gprime(n):
    arr = []
    d = 2
    t = n
    while d**2 <= t:
        while t % d == 0:
            arr.append(d)
            t //= d
        d += 1
    if t > 1:
        arr.append(t)
    return arr
for i in range(3_600_001, 4_500_000):
    a = gprime(i)
    if len(a) == 3 and has35(a[0]) and has35(a[1]) and has35(a[2]):
        print(i, max(a))
