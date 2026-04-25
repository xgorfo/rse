def f(x, A):
    c = 30 <= x <= 82
    return (x % A == 0) or (not(c)) or (not(x % 41 == 0))
for A in range(10_000, 1, -1):
    if all(f(x, A) for x in range(1, 10_000)):
        print(A)
        break