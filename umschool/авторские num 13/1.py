from  ipaddress import *

host = ip_address("67.67.67.52") # адрес устройства из условия
bcast = ip_address("67.67.67.55") # широковещательный из условия

for mask in range(33): # Перебираем маску, потому что она не дана в условии
    net = ip_network(f"{host}/{mask}", strict=False) # с помощью ip и подобранной маски делаю сеть
    if net.broadcast_address == bcast and host != net.network_address :
        # чтобы маска была правильной широковещательный адрес сети должен быть таким же как у условии,
        # при этом адрес устройства не должен быть адресом сети (логика)
        print(net)
        print(67+67+67+48)
