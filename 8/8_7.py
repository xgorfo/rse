from itertools import *
cnt = 0
for w in product('0123456789', repeat = 4):
    word = ''.join(w)
    word1 = word.replace('1', 'н').replace('3', 'н').replace('5', 'н').replace('7', 'н').replace('9', 'н')
    word1 = word1.replace('0', 'ч').replace('2', 'ч').replace('4', 'ч').replace('6', 'ч').replace('8', 'ч')
    if len(set(word)) == 4 and word[0] != '0':
        if 'чч' not in word1 and 'нн' not in word1:
            cnt += 1
print(cnt)
