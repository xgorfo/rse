arr = []
for n in range(1, 10_000):
    n2 = bin(n)[2:]
    n2s = n2.count('1')
    if n2s % 3 == 0:
        n2 = n2 + n2[-2] + n2[-1]
    else:
        ostat = bin((n2s % 3) * 3)[2:]
        n2 = n2 + ostat
    R = int(n2, 2)
    if R >= 300:
        arr.append(n)
print(min(arr))
