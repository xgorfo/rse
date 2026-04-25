from itertools import *
num = 0
for w in product(sorted('аоу'), repeat = 5):
    word = ''.join(w)
    num += 1
    if word[0] == 'о':
        print(num)
        break