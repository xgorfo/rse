from ipaddress import *
net = ip_network('162.198.75.44/255.255.240.0', 0)
cnt = -1
for ip in net:
    cnt += 1
    if str(ip) == '162.198.75.44':
        print(cnt)
