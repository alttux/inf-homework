from ipaddress import *

net = ip_network('201.79.33.112/255.255.192.0', 0)
c = 0
for ip in net:
    if f'{ip:b}'[16:].count('1') > f'{ip:b}'[:16].count('1'):
        c+=1

print(c)