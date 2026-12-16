from ipaddress import *

net = ip_network('173.22.96.0/255.255.224.0', strict=False)
c = 0
for ip in net:
    if f'{ip:b}'.count('1') % 2 == 0:
        c+=1

print(c)