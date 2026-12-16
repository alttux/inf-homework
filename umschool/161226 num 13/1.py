from ipaddress import *

net = ip_network('198.51.100.173/255.255.255.248', 0)
c =0
for ip in net:
    if f'{ip:b}'.count('1') % 2 != 0:
        c+=1

print(c)
