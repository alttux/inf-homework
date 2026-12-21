import ipaddress

net = ipaddress.ip_network("52.4.0.4/255.224.0.0", strict=False) # Сеть из условия
count = 0 # Счетчик

for ip in net: # Перебор айпишников
    b = f"{ip:b}" # бинарный ip
    if b == b[::-1]: # ip равен самому себе перевернотому
        count += 1 # тогда делаем +1 к счетчику

print(count)