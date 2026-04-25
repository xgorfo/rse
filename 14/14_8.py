arr = []
for x in range(1, 22):
    t1 = int('8293402', 21) + x * 21
    t2 = int('2924007', 21) + x * 21 + x * 21**2
    t3 = int('6756408', 21) + x * 21
    s = t1 + t2 + t3
    if s % 20 == 0:
        print(s // 20)
