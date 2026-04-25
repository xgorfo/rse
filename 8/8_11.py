from itertools import *
num = 0
arr = []
for w in product(sorted('сдайегэ'), repeat = 6):
    word = ''.join(w)
    num += 1
    if 'егэ' in word:
        arr.append(num)
print(sum(arr))

