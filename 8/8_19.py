from itertools import *
dig = '0123456789AB'
cnt = 0
for w in product(dig, repeat = 6):
    word = ''.join(w)
    h9 = word.count('A') + word.count('B')
    if word[0] != '0' and word.count('7') == 1 and h9 <= 3:
        cnt += 1
print(cnt)