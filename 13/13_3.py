from ipaddress import *
for mask in range(16, 25):
    net = ip_network(f'255.112.128.136/{mask}', 0)
    flag = 1
    for ip in net:

        ip2 = bin(int(ip))[2:].zfill(32)
        if ip2[:16].count('1') < ip2[16:].count('1'):
            flag = 0
            break
    if flag:
        print(mask)
        print(int('11111100', 2))

