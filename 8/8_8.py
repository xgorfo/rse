from itertools import *
cnt = 0
for w in product('01234567', repeat = 5):
    word = ''.join(w)
    word1 = word.replace('0', 'ч').replace('2', 'ч').replace('4', 'ч').replace('6', 'ч')
    word1 = word1.replace('1', 'н').replace('3', 'н').replace('5', 'н').replace('7', 'н')
    if (word[-1] == '2' or word[-1] == '6') and word.count('7') <= 2:
        if word1[0] == 'ч' and word[0] != '0':
            cnt += 1
print(cnt)


