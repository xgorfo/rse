
s = open('24_12111.txt').readline()
cnt = 0
mx = 0
for j in range(3):
    for i in range(j, len(s) - 2, 3):
        if s[i:i + 3] == 'HPY' or s[i:i + 3] == 'NYN':
            cnt += 1
            mx = max(mx, cnt)
        else:
            cnt = 0
    cnt = 0
print(mx)
