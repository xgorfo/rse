from ipaddress import *
net = ip_network('158.129.45.123/255.255.0.0', 0)
cnt = 0
for ip in net:
    a = bin(int(ip))[2:].zfill(32)
    if (a[16:].count('1') / a[:16].count('1')) > 2:
        cnt += 1
print(cnt)


