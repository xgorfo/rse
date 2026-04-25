from itertools import *
num = 0
cnt = 0
for w in product(sorted('зима'), repeat = 5):
    word = ''.join(w)
    num += 1
    s = word.count('з')
    i = word.count('и')
    m = word.count('м')
    a = word.count('а')
    if (word[0] == 'з' or word[0] == 'м') and (word[-1] == 'и' or word[-1] == 'а') :
        cnt += 1
print(cnt)
