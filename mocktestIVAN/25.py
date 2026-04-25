for i in range(1_350_050, 1_350_050 + 1_000_000):
    arr = []
    for j in range(2, int(i ** 0.5) + 1):
        if i % j == 0:
            if str(j)[-2:] == '11'and j != '11':
                arr.append(j)
            if str(i // j)[-2:] == '11'and (i // j) != '11':
                arr.append(i // j)
    if arr:
        print(i, min(arr))

