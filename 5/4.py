res = []
for n in range(100000, 1, -1):
    n2 = bin(n)[2:]
    if n % 2 == 0:
        n2 += '10'
    else:
        n2 = '1' + n2 + '01'
    R = int(n2, 2)
    if R < 30:
        res.append(n)
print(max(res))