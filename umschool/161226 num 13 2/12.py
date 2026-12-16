from ipaddress import *
for a in range(16, 25):
    net = ip_network(f'255.182.7.91/{a}', 0)
    if all(f'{ip:b}'[:16].count('1') >=  f'{ip:b}'[16:].count('1') for ip in net):
        print(a)

print(int('11111111', 2), int('11111111', 2), int('11000000', 2))
00000000