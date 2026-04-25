s = [int(x) for x in open('17_23201.txt')]
min7 = min([x for x in s if (100 <= x <= 999 and str(x)[-1] == '7')])
res = []
for i in range(len(s) - 1):
    if (((100 <= s[i] <= 999 and not(100 <= s[i + 1] <= 999)) or (100 <= s[i + 1] <= 999 and not(100 <= s[i] <= 999))) and ((s[i] + s[i + 1]) % min7 == 0)):
        res.append(s[i] + s[i + 1])
print(len(res), min(res))
