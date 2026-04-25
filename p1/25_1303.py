def f(n):
    i = 2
    a = []
    while i**2<n:
        if n%i == 0:
            a.append(i)
            a.append(n//i)
        i+=1
    if len(a) == 0:
        return 0
    return max(a)+min(a)
n = 452_022
cnt = 0
while cnt <5:
    m = f(n)
    if m%7 ==3:
        print(n, m)
        cnt+=1
    n+=1
"""cnt = 0
x = 452_021 + 1
while cnt < 5:
    M = 0
    for i in range(2, int(x ** 0.5) + 1):
        if x % i == 0 and i * i != x:
            M += (i + x//i)
            break
    if M % 7 == 3:
        print(x, M)
        cnt += 1
    x += 1"""