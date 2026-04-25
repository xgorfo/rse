from itertools import *
num = 0
for w in sorted(product('клрт', repeat = 4)):
    word = ''.join(w)
    num += 1
    if num == 67:
        print(word)