s = [int(x) for x in open('17.txt')]
arr = []
for i in range(len(s) - 2):
    if max(s[i], s[i + 1], s[i + 2]) * min(s[i], s[i + 1], s[i + 2]) > sum([x for x in s if x < 0]):
        arr.append(s[i] + s[i + 1] + s[i + 2])
print(len(arr), max(arr))