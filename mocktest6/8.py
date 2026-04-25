from itertools import *

num = 0
cnt = 0
for w in product(sorted('творилка'), repeat = 6):
    word = ''.join(w)
    num += 1
    if word in ('виктор', 'кирилл'):
        cnt += num
print(cnt)
