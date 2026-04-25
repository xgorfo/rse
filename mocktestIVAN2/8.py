from itertools import *
cnt = 0
for w in product('01234567', repeat = 5):
    word = ''.join(w)
    word1 = word.replace('1','н').replace('3','н').replace('5','н').replace('7','н')
    if word.count('6') == 1 and word[0] != '0':
        if '6н' not in word1 and 'н6' not in word1:
            cnt += 1
print(cnt)
