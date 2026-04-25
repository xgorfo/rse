from ipaddress import *
net = ip_network('192.168.248.176/255.255.255.240', 0)
cnt = 0
for ip in net:
    if (bin(int(ip))[2:].zfill(32)).count('1') == (bin(int(ip))[2:].zfill(32)).count('0'):
        cnt += 1
print(cnt)