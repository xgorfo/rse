from ipaddress import *
for A in range(16, 25):
    flag = True
    net = ip_network(f'127.63.67.1/{A}', 0)
    for ip in net:
        a = bin(int(ip))[2:].zfill(32)
        if a[:16].count('1') < a[16:].count('1'):
            flag = False
    if flag:
        print(A)