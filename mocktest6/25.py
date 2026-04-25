from fnmatch import *
cnt = 0
arr = []
for i in range(2026, 10**10 + 1, 2026):
    if fnmatch(str(i), '??2*2??'):
        if str(i) == str(i)[::-1]:
            print((i, i // 2026))
