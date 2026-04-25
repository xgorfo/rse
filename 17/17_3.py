s = [int(x) for x in open('17_21416.txt')]
res = []
negative = sum([x for x in s if x < 0])
for i in range(len(s) - 2):
    a,b,c = s[i],s[i+1],s[i+2]
    if max(a,b,c) * min(a,b,c) > negative:
        res.append(a + b + c)
print(len(res), abs(max(res)))
