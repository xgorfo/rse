f = open('input.txt')
s = int(f.readline())
arr = []
for s in f:
    st, time = map(int, s.split())
    end = st + time
    arr.append([end, st])
arr.sort()
ans = [arr[0][0]]
for end, st in arr[1:]:
    if st >= ans[-1]:
        ans.append(end)
mxst = 0
for end, st in arr:
    if st > mxst:
        mxst = st
breakmx = mxst - ans[-2]
print(len(ans), breakmx)



