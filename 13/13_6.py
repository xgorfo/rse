from ipaddress import *
for mask in range(33):
    net = ip_network(f'48.95.137.38/{mask}', 0)
    print(net, bin(int(mask))[2:].zfill(32))