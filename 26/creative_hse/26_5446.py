file = open('26_5446.txt')
pipes = int(file.readline())
pocket = []

for line in file:
    D, S = map(int, line.split())
    innerD = D - 2 * S
    pocket.append((innerD, D)) # внутренний, внешний
pocket.sort(reverse = True)

size = [1]* pipes
for i in range(pipes):
    for j in range(i):
        if pocket[i][1] + 3 <= pocket[j][0]:
            if size[j] + 1 > size[i]:
                size[i] = size[j] + 1
mx = 0 # длина пакета
mxd = 0
for i in range(pipes):
    if size[i] > mx:
        mx = size[i]
for i in range(pipes):
    if size[i] == mx:
        if pocket[i][1] > mxd:
            mxd = pocket[i][1]
print(mx, mxd)