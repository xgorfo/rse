
alph = '0123456789a'
for x in alph:
    t1 = int(f'3364{x}', 11)
    t2 = int(f'{x}7946', 12)
    t3 = int(f'55{x}87', 14)
    if t1 + t2 == t3:
        print(t3)