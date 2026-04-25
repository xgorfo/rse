s = [int(x) for x in open('17_11236.txt')]
res = []
min2 = min([x for x in s if 10 <= x <= 99])
max4 = max([x for x in s if (1000 <= x <= 9999) and (str(x)[-1] == '1')])
for i in range(len(s) - 2):
    a = s[i]
    b = s[i+1]
    c = s[i+2]
    if ((a > min2**2 and b > min2**2 and c < min2**2) or (a > min2**2 and b < min2**2 and c > min2**2) or (a < min2 ** 2 and b > min2 ** 2 and c > min2 ** 2)) and ((abs(a) * abs(b) * abs(c)) % max4 == 0):
        res.append(abs(a) + abs(b) + abs(c))
print(len(res), max(res))

