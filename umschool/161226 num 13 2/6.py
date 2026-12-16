from ipaddress import *

net = ip_network('141.203.17.66/255.240.0.0', 0)

print(net[-2])