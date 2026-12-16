from ipaddress import *

for a in range(256):
    net = ip_network(f'127.254.{a}.15/255.255.224.0', 0)
    if all(f'{ip:b}'[:16].count('1') >=  f'{ip:b}'[16:].count('1') for ip in net):
        print(a)