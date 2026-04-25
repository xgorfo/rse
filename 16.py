from functools import *
@lru_cache(100)
def f(n):
    if n < 10:
        return 3
    else:
        return (n + 4) * f(n - 5)
for i in range(1, 257_500):
    f(i)
print((f(257_487) // 683 + f(257_477) // 67) // f(257_472))