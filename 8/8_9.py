from itertools import *
a = '1357'
b = '2468'
cnt = 0
for w in product(a,b,a,b,a,b,a,b,a,b,a):
    word = ''.join(w)
    cnt1 = word.count('1')
    cnt2 = word.count('2')
    cnt3 = word.count('3')
    cnt4 = word.count('4')
    cnt5 = word.count('5')
    cnt6 = word.count('6')
    cnt7 = word.count('7')
    cnt8 = word.count('8')
    if cnt1 <= 4 and cnt2 <= 4 and cnt3 <= 4 and cnt4 <= 4 and cnt5 <= 4 and cnt6 <= 4 and cnt7 <= 4 and cnt8 <= 4:
        cnt += 1
print(cnt * 2)

