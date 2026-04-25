f = open('9.txt')
num = 0
for s in f:
    num += 1
    a = [int(x) for x in s.split()]
    a1 = [x for x in a if a.count(x) == 1]
    a2 = [x for x in a if a.count(x) == 2]
    if len(a1) == 3 and len(a2) == 4 and (sum(a2) / len(a2)) < max(a1):
        print(num)
        break
print((276*2**10*8)/ (10*862))