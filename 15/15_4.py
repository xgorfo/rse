def f(x, A):
    return (not(((x & 52) != 0) and ((x & 48) == 0))) or (not((x & A) == 0))
for A in range(0, 1000):
    if all(f(x, A) for x in range(0, 1000)):
        print(A)