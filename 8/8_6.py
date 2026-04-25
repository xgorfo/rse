from itertools import *
num = 0
for w in product(sorted('цитрус'), repeat = 5):
    word = ''.join(w)
    num += 1
    if word.count('и') == 2 and 'цц' not in word:
        print(num)
