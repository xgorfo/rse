res = []
for n in range(100, 1000):
    a = str(int((str(n)[0]))**2 + int((str(n)[1]))**2)
    b = str(int(str(n)[1])**2 + int(str(n)[2])**2)
    if int(a) > int(b):
        c = a + b
    else:
        c = b + a
    if int(c) == 9010:
        res.append(str(n))
print(min(res))
