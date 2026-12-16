from ipaddress import *

net = ip_network('77.88.22.99/255.255.128.0', 0)

print(net[-1])
print(77+88+127+255)