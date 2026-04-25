from itertools import *
num = 0
cnt = 0
for w in product(sorted('росомаха'), repeat = 8):
    word = ''.join(w)
    p = word.count('р')
    o = word.count('о')
    s = word.count('с')
    m = word.count('м')
    a = word.count('а')
    h = word.count('х')
    word = word.replace('р', 's').replace('с', 's').replace('м', 's').replace('х', 's').replace('о', 'g').replace('а', 'g')
    if p == 1 and o == 2 and s == 1 and m == 1 and a == 2 and h == 1 and 'gg' not in word and 'ss' not in word:
        cnt += 1
print(cnt)
