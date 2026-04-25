from ipaddress import *
cnt = 0
for mask in range(33):
    net = ip_network(f'251.211.38.240/{mask}', 0)
    if ip_address('251.211.38.0') == net.network_address:
            cnt += 1

print(cnt)