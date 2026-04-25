from ipaddress import ip_address, ip_network
mx = 0
net = ip_network('95.24.16.0/255.255.240.0', 0)
for ip in net:
    if (bin(int(ip))[2:].zfill(32)).count('1') >= mx:
        mx = bin(int(ip))[2:].zfill(32).count('1')
        ma_ip = ip
        print(ma_ip)
