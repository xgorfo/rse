def f(n):
    p = 25 <= n <= 64
    q = 40 <= n <= 115
    a = a1 <= n <= a2
    return (not p) or (not((q) and (not(a)) or (not(p))))
d = [y for x in [25, 40, 64, 115] for y in [x - 0.1, x, x + 0.1]]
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


