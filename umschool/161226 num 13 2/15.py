from ipaddress import ip_network

for a in range(32,1, -1):
    net = ip_network(f'157.38.211.90/{a}', 0)
    c = 0
    for ip in net:
        if f'{ip:b}'.count('1') == 12:
            c += 1
    if c == 11:
        print(a)