from itertools import *
num = 0
for w in sorted(product('парус', repeat = 5)):
    num += 1
    word = ''.join(w)
    if word.count('у') <= 1 and 'аа' not in word:
        print(num)
