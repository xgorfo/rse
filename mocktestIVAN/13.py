from ipaddress import *
cnt = 0
net = ip_network('112.208.0.0/255.255.128.0', False)
for ip in net:
    if bin(int(ip)).count('1') % 11 == 0:
        cnt += 1
print(cnt)