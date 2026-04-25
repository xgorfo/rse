from itertools import product
cnt = 0
alph = '0123456789aaa'
for w in product(alph, repeat = 6):
    word = ''.join(w)
    if word[0] != '0' and word.count('0') == 2 and word.count('aa') == 1:
        cnt += 1
print(cnt)
print(6256/12)
