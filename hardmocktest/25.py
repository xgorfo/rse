def prime_factors_set(x):
    s = set()
    d = 2
    while d * d <= x:
        if x % d == 0:
            s.add(d)
            while x % d == 0:
                x //= d
        d += 1
    if x > 1:
        s.add(x)
    return s

count = 0
results = []
for n in range(9999, 0, -1):
    factors = prime_factors_set(n)
    if not factors:
        continue
    M = 1
    for p in factors:
        M *= p
    if M % 1000 == 143:
        results.append((n, M))
        count += 1
        if count == 5:
            break

# Сортируем по возрастанию n для ответа
results.sort(key=lambda x: x[0])

for n, M in results:
    print(n, M)