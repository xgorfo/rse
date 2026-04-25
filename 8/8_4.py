from itertools import *
cnt = 0
for w in product('зима', repeat = 5):
    word = ''.join(w)
    if (word[0] == 'з' or word[0] == 'м') and (word[-1] == 'и' or word[-1] == 'а'):
        cnt += 1
print(cnt)