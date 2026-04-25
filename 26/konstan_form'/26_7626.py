f = open('26_7626.txt')
s = int(f.readline())
s1 = f.readline()
arr = []
for a in f:
    start, end = map(int, a.split())
    arr.append((start, end))
arr.sort()
ans = [0] * s
people = 0
num = 0
for a in arr:
    for b in range(len(ans)):
        if a[0] >= ans[b]:
            ans[b] = a[1] + 1
            people += 1
            num = b + 1
            break
print(people, num)


