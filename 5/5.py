res = []
for n in range(1000, 10000):
    n2 = bin(n)[2:]
    n2r = str(int(n2[::-1]))
    if int(n2r,2) == 29:
        res.append(n)
print(min(res))