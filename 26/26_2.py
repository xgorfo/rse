f = open('26_6_6.txt')
s1, s2 = map(int, f.readline().split())
s = sorted([int(x) for x in f], reverse=True)
print(s[-1])