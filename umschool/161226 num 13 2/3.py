from ipaddress import *

net = ip_network('1.1.1.1/255.255.254.0', strict=False)
c = 0
for ip in net:
    c+=1

print(c)