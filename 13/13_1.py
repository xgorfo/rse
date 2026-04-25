from ipaddress import *
cnt = 0
net = ip_network('211.67.112.134/255.255.255.192', strict=False)
for ip in net:
    ip2 = bin(int(ip))[2:].zfill(32)
    if ip2[:16].count('1') >= ip2[16:].count('1'):
        cnt += 1
print(cnt)