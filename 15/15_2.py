def f(x, A):
    return (not(x % 128 == 0)) or ((x % A == 0) or (not(x % 80 == 0)))
for A in range(1, 1000):
    if all(f(x, A) for x in range(1, 1000)):
        print(A)


