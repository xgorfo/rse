from math import *

def cent(n):
    m = []
    for point in n:
        s = sum(dist(point, p) for p in n)
        m.append([s, point])
    return min(m)[-1]

points = [list(map(float, p.replace(',', '.').split())) for p in open('27A.txt')]
claster1 = []
claster2 = []

for p in points:
    x, y = p[0], p[1]
    if y > 0:
        claster1.append((x, y))
    else:
        claster2.append((x, y))
centr1 = cent(claster1)
centr2 = cent(claster2)

sx = centr1[0] + centr2[0]
sy = centr1[1] + centr2[1]
print(sx * 10_000, sy * 10_000)

points = [list(map(float, p.replace(',', '.').split())) for p in open('27B.txt')]

claster1 = []
claster2 = []
claster3 = []

for p in points:
    x, y = p[0], p[1]
    if x > 0 and x < 10:
        claster1.append((x, y))
    if y < -30:
        claster2.append((x, y))
    if x > 18:
        claster3.append((x, y))
cent1 = cent(claster1)
cent2 = cent(claster2)
cent3 = cent(claster3)
newclas1 = [x for x in claster1 if x != cent1]
newclas2 = [x for x in claster2 if x != cent2]
newclas3 = [x for x in claster3 if x != cent3]
newcent1 = cent(newclas1)
newcent2 = cent(newclas2)
newcent3 = cent(newclas3)
sx1 = newcent1[0] + newcent2[0] + newcent3[0]
sy1 = newcent1[1] + newcent2[1] + newcent3[1]
print(sx1 * 10000, sy1 * 10000)