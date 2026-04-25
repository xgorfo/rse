from ipaddress import *
cnt = 0
m = 10000000000000
for mask in range(33):
    net = ip_network(f'84.202.77.161/{mask}', 0)
    if ip_address('84.202.0.0') == net.network_address:
        s = net.num_addresses
        if s < m:
            m = s
print(m)
