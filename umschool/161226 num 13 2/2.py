from ipaddress import *


net = ip_network('114.126.104.124/255.255.255.240', 0)

for num, ip in enumerate(net):
    if ip == ip_address('114.126.104.124'):
        print(num)