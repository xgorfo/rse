arr = []
def f(n):
    s = ''
    while n:
        s = str(n % 3) + s
        n //= 3
    return s
for i in range(1, 10000):
    n3 = f(i)
    if i % 3 == 0:
        n3 = n3 + n3[-2] + n3[-1]
    else:
        summ = (n3.count('1') + n3.count('2')) * 3
        n3 = n3 + f(summ)
    R = int(n3, 3)
    if R % 2 != 0 and R > 208:
        arr.append(R)
print(min(arr))
