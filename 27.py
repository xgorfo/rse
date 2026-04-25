from math import *
def cent(n):
    m = []
    for point in n:
        s = sum(dist(point, p) for p in n)
        m.append([s, point])
    return min(m)[-1]

points = [list(map(float, p.replace(',', '.').split())) for p in open("27.txt")]
clasters1 = []
clasters2 = []
for p in points:
    x, y = p[0], p[1]
    if y > 15:
        clasters1.append([x, y])
    else:
        clasters2.append([x, y])
centr = cent(clasters1)
centr2 = cent(clasters2)
if len(clasters1) > len(clasters2):
    A1 = len(clasters1)
else:
    A1 = len(clasters2)
A2 = dist(centr, [1, 1.5])
A21 = dist(centr2, [1, 1.5])
sumA2 = A2 + A21
print(A1, int(sumA2 * 10_000))

points = [list(map(float, p.replace(',', '.').split())) for p in open("27B.txt")]
clasters1 = []
clasters2 = []
clasters3 = []
for p in points:
    x, y = p[0], p[1]
    if y > 25:
        clasters1.append([x, y])
    elif x > 25:
        clasters2.append([x, y])
    else:
        clasters3.append([x, y])
centr = cent(clasters1) # макс
centr2 = cent(clasters2)
centr3 = cent(clasters3) # ср
b1 = -1
for p in clasters3:
    if dist(p, centr3) <= 1.2:
        b1 += 1
arr = []
for p in clasters1:
    if dist(p, centr) == 0:
        continue
    arr.append(dist(p, centr))
b2 = min(arr)
print(b1, int(b2 * 10_000))


