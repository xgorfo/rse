s = [int(x) for x in open('17_9786.txt')]
max25 = max([x for x in s if str(abs(x))[-2:] == '25'])
res = []
for i in range(len(s) - 2):
    a = s[i]
    b = s[i+1]
    c = s[i+2]
    cnt = sum(1000 <= abs(x) <= 9999 for x in (a, b, c))
    if cnt <= 2 and (a + b + c) <= max25:
        res.append(a + b + c)
print(len(res), max(res))
