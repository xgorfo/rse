f = open('26_6_2.txt')
s1 = f.readline()
s = sorted([int(x) for x in f], reverse=True)
arr = [s[0]]
for i in s:
    if arr[-1] - i >= 11:
        arr.append(i)
print(len(arr), arr[-1])
