def f(n):
    p = 17 <= n <= 58
    q = 29 <= n <= 80
    a = a1 <= n <= a2
    return p <= (((q) and (not a)) <= (not p))
d = [y for x in [17, 29, 58, 80] for y in [x - 0.1, x, x + 0.1]]
res = []
for a1 in d:
    for a2 in d:
        flag = 1
        if a2 >= a1:
            for x in d:
                if f(x) == 0:
                    flag = 0
                    break
            if flag:
                res.append(a2 - a1)
print(round(min(res)))

