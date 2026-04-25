f = open('input.txt')
s = f.readline()

arr = [0] * 1500
for s in f:
    start, end = map(int, s.split())
    arr[start] += 1
    arr[end] -= 1
ans = []
piki = 0
che = 0
lenght = 0
for x in range(len(arr)):
    che += arr[x]
    ans.append(che)
maxpeople = max(ans)
for x in range(len(ans)):
    if ans[x] == maxpeople:
        lenght += 1
    else:
        if lenght > 0:
            piki += 1
        lenght = 0
if ans[1499] == maxpeople:
    piki += 1
print(piki, maxpeople)