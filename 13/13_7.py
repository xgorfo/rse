from ipaddress import *
net = ip_network('157.180.63.114/255.255.255.248', 0)
cnt = 0
for ip in net:
    a = bin(int(ip))[2:].zfill(32)
    if a[:16].count('1') < a[16:].count('1'):
        cnt += 1
print(cnt)

