s = [int(x) for x in open('17.txt')]
max3 = max([x for x in s if 100 <= x <= 999])
arr = []
for i in range(0, len(s) - 2):
    cnt = (100 <= s[i] <= 999) + (100 <= s[i + 1] <= 999) + (100 <= s[i + 2] <= 999)
    if cnt == 2:
        if (s[i] * s[i + 1] * s[i + 2]) % max3 == 0:
            arr.append(s[i] + s[i + 1] + s[i + 2])
maxabs = max(abs(x) for x in arr)
print(len(arr), maxabs)