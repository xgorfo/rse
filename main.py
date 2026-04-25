from functools import lru_cache

@lru_cache(None)
def G(n):
    if n >= 265182:
        return n / 4 + 12
    return 18 + G(n + 38)

@lru_cache(None)
def F(n):
    if n >= 30:
        return F(n - 5) + 5123
    return 4 * (G(n - 15) - 30)

for i in range(265182, -100, -38):
    G(i)

print(int(F(2026)))
