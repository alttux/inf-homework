from ipaddress import *

net = ip_network('252.32.33.87/255.255.0.0', 0)
c =0
for ip in net:
    if f'{ip:b}'[16:].count('1') > 2*f'{ip:b}'[:16].count('1'):
        c+=1

print(c)