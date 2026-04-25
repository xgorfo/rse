from ipaddress import *
for x in range(0, 256):
    flag = True
    net = ip_network(f'254.127.{x}.9/255.255.240.0', 0)
    for ip in net:
        a = bin(int(ip))[2:].zfill(32)
        if a[:16].count('1') <= a[16:].count('1'):
            flag = False
    if flag:
        print(x)



