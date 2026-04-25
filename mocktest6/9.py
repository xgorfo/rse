f = open('9.txt')
s = f.readline()
num = 0
summ = 0
for s in f:
    num += 1
    a = [int(x) for x in s.split()]
    if (max(a) - (sum(a)/7)) <= min(a):
        for i in range(0, len(a)):
            if a[i] % 2 != 0:
                summ += a[i]
                if summ % 2 == 0:
                    print(num)

