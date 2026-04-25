from ipaddress import *
cnt = 0
for mask in range(33):
    net = ip_network(f'218.48.192.56/{mask}', 0)
    if net.network_address == ip_address('218.48.192.0'):
        if net.num_addresses - 2 >= 500:
            cnt += 1
print(cnt)