f = open('9.txt')
num = 0
for s in f:
    num += 1
    a = [int(x) for x in s.split()]
    a1 = [x for x in a if a.count(x) == 1]
    a3 = [x for x in a if a.count(x) == 3]
    if len(a1) == 3 and len(a3) == 3 and sum(a1) == sum(a3):
        print(sum(a))
print(2*2**20/39)