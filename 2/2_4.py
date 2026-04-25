print('x y w z f')
for x in range(2):
    for y in range(2):
        for w in range(2):
            for z in range(2):
                f = ((w <= z) == (x <= (not(y))) and (x or z))
                print(x, y, w, z, f)