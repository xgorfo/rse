s = [int(x) for x in open('17_23563.txt')]
min35 = min([x for x in s if (x > 0 and x % 35 == 0)])
res = []
for i in range(len(s) - 1):
    if s[i] != s[i + 1] and (abs(s[i] - s[i + 1]) % min35 == 0):
        res.append(s[i] + s[i + 1])
print(len(res), max(res))
