from ipaddress import ip_network

for a in range(32, 1, -1):
    net_1 = ip_network(f'77.140.201.18/{a}', 0)
    net_2 = ip_network(f'77.140.230.33/{a}', 0)
    if net_1 == net_2:
        print(len([ip for ip in net_1 if f'{ip:b}'.count('1') % 7 == 0]))