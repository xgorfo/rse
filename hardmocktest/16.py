from functools import *
@lru_cache(None)
def f(n):
    if n <= 4:
        return 3*n + 1
    if n > 4 and n % 4 == 0:
        return f(n - 4) + n - 1
    if n > 4 and n % 4 != 0:
        return f(n + 4) + n + 1
cnt = 0
for i in range(1, 1000):
    try:
        if 1000 <= f(i) <= 9999:
            cnt += 1
    except:
        ...
print(cnt)