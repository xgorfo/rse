print('x y w z F')
for x in range(2):
    for y in range(2):
        for w in range(2):
            for z in range(2):
                F = (not(x or y)) and (not(w)) or (not(z or w)) and y
                if F:
                    print(x, y, w, z, F)