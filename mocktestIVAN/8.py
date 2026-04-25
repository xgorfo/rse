from itertools import *
cnt = 0
for w in product('012345678', repeat = 5):
    word = ''.join(w)
    if word[0]!= '0' and word.count('5') == 1 and word[0] != word[1] and word[1] != word[2] and word[2] != word[3] and word[3] != word[4]:
        cnt += 1
print(cnt)