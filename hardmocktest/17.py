s = [int(x) for x in open('17.txt')]
mx = max([x for x in s])
arr = []
for i in range(len(s) - 2):
    if (100 <= s[i] <= 999) or (100 <= s[i + 1] <= 999) or (100 <= s[i + 2] <= 999):
        if ((s[i] % 12 == mx % 8) and (s[i + 1] % 12 != mx % 8) and (s[i + 2] % 12 != mx % 8)) or ((s[i + 1] % 12 == mx % 8) and (s[i] % 12 != mx % 8) and (s[i + 2] % 12 != mx % 8)) or ((s[i + 2] % 12 == mx % 8) and (s[i] % 12 != mx % 8) and (s[i + 1] % 12 != mx % 8)):
            if ((s[i] % 22 == mx % 18) and (s[i + 1] % 22 != mx % 18) and (s[i + 2] % 22 != mx % 18)) or ((s[i + 1] % 22 == mx % 18) and (s[i] % 22 != mx % 18) and (s[i + 2] % 22 != mx % 18)) or ((s[i + 2] % 22 == mx % 18) and (s[i] % 22 != mx % 18) and (s[i + 1] % 22 != mx % 18)):
               arr.append(s[i] + s[i + 1] + s[i + 2])
print(len(arr), max(arr))

