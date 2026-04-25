from ipaddress import *
net = ip_network('111.222.0.124/255.255.224.0', False)
for ip in net:
    a = bin(int(ip))[2:].zfill(32)
    if (a.count('1') * a.count('0')) % 2 != 0:
        print(ip)
print(int('01111110', 2))