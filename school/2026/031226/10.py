from ipaddress import *

ip = ip_address('137.219.220.63')

for zeros in range(1, 33):
    net = ip_network(f'{ip}/{32-zeros}', 0)
    if ip != net.broadcast_address:
        print(zeros)
        break
