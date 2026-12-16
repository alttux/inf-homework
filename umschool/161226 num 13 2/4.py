from ipaddress import *

net = ip_network('148.56.56.112/255.255.255.192', strict=False)

c = 0

for ip in net:
    c+=1

print(c)