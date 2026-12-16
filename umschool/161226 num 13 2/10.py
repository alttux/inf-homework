from ipaddress import *

net = ip_network('184.142.9.120/255.255.255.224', 0)
c = 0
for ip in net:
    if f'{ip:b}'.count('0') % 3 == 0:
        c+=1

print(c)