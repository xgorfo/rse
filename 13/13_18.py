from ipaddress import ip_address, ip_network
cnt = 0
net = ip_network('172.16.80.0/255.255.248.0', 0)
for ip in net:
    if (bin(int(ip))[2:].zfill(32)).count('1') % 2 != 0:
        cnt += 1
print(cnt)