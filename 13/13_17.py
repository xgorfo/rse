from ipaddress import ip_address, ip_network

net = ip_network('143.168.72.213/255.255.255.240', 0)
print(net[-2])