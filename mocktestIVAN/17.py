s = [int(x) for x in open('17.txt')]
max19 = max([x for x in s if x % 19 == 0])
arr = []
for i in range(len(s) - 1):
    if s[i] > max19 or s[i + 1] > max19:
        arr.append(s[i] + s[i + 1])
print(len(arr), max(arr))
