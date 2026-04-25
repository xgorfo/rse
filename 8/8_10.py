from itertools import *
num = 0
for w in product(sorted('поленица'), repeat = 5):
    word = ''.join(w)
    num += 1
    if num % 2 != 0 and word[0] != 'а' and word[-1] != 'а' and word.count('л') >= 3:
        print(num)
        break




