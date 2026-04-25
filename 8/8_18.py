from itertools import *
num = 0
cnt = 0
for w in product(set('012345678'), repeat = 5):
    word = ''.join(w)
    q = word.replace('1', 'n').replace('3', 'n').replace('7', 'n')
    if word[0] != '0' and '5n' not in q and 'n5' not in q and word.count('5') == 1:
        cnt += 1
print(cnt)