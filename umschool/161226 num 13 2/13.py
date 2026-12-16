from ipaddress import *


for a in range(16, 25):
    net = ip_network(f'239.127.22.40/{a}', 0)
    if all(f'{ip:b}'[:16].count('1') >=  f'{ip:b}'[16:].count('1') for ip in net):
        print(a)