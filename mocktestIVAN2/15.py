def f(x, a):
    p = 2508 <= x <= 2570
    return (x % a == 0) or ((not(p)) or (not(x % 214 == 0)) or ((x + a) <= 5286))
for a in range(10_000, 1, -1):
    if all(f(x, a) for x in range(1, 10_000)):
        print(a)
        break