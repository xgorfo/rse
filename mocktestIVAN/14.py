for x in range(25):
    t1 = int('11353012', 25) + x*25**2
    t2 = int('135021', 25) + x*25**2
    s = t1 + t2
    if s % 24 == 0:
        print(s//24)