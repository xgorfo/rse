res = []
for n in range(1000, 10_000):
    a = int(str(n)[0]) * int(str(n)[1])
    b = int(str(n)[0]) * int(str(n)[2])
    c = int(str(n)[0]) * int(str(n)[3])
    ssort = sorted([a, b, c])
    d = int(str(ssort[-2]) + str(ssort[-1]))
    if d == 5472:
        res.append(n)
print(min(res))