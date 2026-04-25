from itertools import *
num = 0
for w in sorted(product('АОУ', repeat = 5)):
    num += 1
    word = ''.join(w)
    if word[0] == 'О':
        print(num)
        break