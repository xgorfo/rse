
alp = sorted('ейнопрт')
def f(n):
    i = 0
    for a in n:
        i = i * 7 + alp.index(a)
    return i


w1 = f('тропен')
w2 = f('перрон')
if w1 > w2:
    w1, w2 = w2, w1
cnt = w2 - w1 + 1
print(cnt)