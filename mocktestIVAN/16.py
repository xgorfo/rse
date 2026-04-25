from functools import lru_cache
@lru_cache(None)
def f(n):
    return g(n - 1)
@lru_cache(None)
def g(n):
    if n <= 9:
        return 3*n
    else: return g(n - 2) + 1
for i in range(1, 50000):
    f(i)
print(f(47995))