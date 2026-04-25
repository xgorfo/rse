f = open('24_13100.txt')
s = f.readline()
cntc = 0
cntd = 0
l = 0
m = 0
r = 0
while r < len(s):
    while cntc <= 2 and cntd <= 2:
        m = max(m, r - l + 1)
        r += 1
        if r == len(s): break
        if s[r] == 'C': cntc += 1
        if s[r] == 'D': cntd += 1
    while not(cntc <= 2 and cntd <= 2):
        if s[l] == 'C': cntc -= 1
        if s[l] == 'D': cntd -= 1
        l += 1
    m = max(m, r - l + 1)
print(m)