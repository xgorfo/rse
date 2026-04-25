s = [int(x) for x in open('17_4705.txt')]
res = []
max3 = max([x for x in s if str(x)[-1] == '3'])
for i in range(len(s) - 1):
    a = str(s[i])
    b = str(s[i + 1])
    if ((a[-1] == '3' and b[-1] != '3') or (b[-1] == '3' and a[-1] != '3')) and (s[i]**2 + s[i+1]**2 >= max3**2):
        res.append(s[i]**2 + s[i + 1]**2)
print(len(res), max(res))