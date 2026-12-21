from ipaddress import *

net = ip_network(f"{ip_address(1128481603)}/255.255.248.0", strict=False)

count = 0
for ip in net.hosts():  # перебор всех адресов устройств (без адреса сети и широковещательного)
    if int(ip) % 67 == 0: # проверка условия
        count += 1 # тогда прибавляем 1 к счетчику

print(count)