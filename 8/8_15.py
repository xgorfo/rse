from itertools import *
num = 0
for w in product(sorted('парус'), repeat = 5):
    word = ''.join(w)
    num += 1
    if word.count('у') <= 1 and 'аа' not in word:
        print(num)
