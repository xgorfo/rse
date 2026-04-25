f = open('9.txt')
cnt = 0
for s in f:
    a = [int(x) for x in s.split()]
    a1 = [x for x in a if a.count(x) == 1]
    a3 = [x for x in a if a.count(x) == 3]
    asort = sorted(a)
    if len(a1) == 4 and len(a3) == 3 and asort[-1] != a3[0]:
        cnt += 1
print(cnt)