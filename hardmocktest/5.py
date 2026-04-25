def f(n):
    s = ''
    while n:
        s = str(n % 7) + s
        n //= 7
    return s
arr = []
for i in range(100, 999):
    n7 = f(i)
    c1 = n7.count('1')
    c2 = n7.count('2')
    c3 = n7.count('3')
    c4 = n7.count('4')
    c5 = n7.count('5')
    c6 = n7.count('6')
    minc = min(c1, c2, c3, c4, c5, c6)
    maxc = max(c1, c2, c3, c4, c5, c6)
    n7 = str(minc) + n7
    n7 = n7 + str(maxc)
    R = int(n7, 7)
    arr.append(R)
print(max(arr))
