from itertools import permutations  # импорт

ans=0  # счетчик

for p in set(map(''.join,permutations('SSSKKCPPPP'))):  # set для того чтобы повторов не было + сразу строку единую делаяю
    # print(p)
    if p[0]=='P' or p[-1]=='P':
        continue  # ручки не стоят в последних местах
    if 'SS' in p:
        continue  # носки не стоят рядом

    k=[i for i,c in enumerate(p) if c=='K']  # спмсок с расположением камней
    if abs(k[0]-k[1])!=1:
        continue  # условие что камни рядом друг с другом

    q=[i for i,c in enumerate(p) if c=='P']  # спмсок с расположением ручек
    for i6 in q:  # руча запуска
        for i7 in q:  # ручка стопа
            if i6==i7 or abs(i6-i7)==1: continue  # проверка что ручки не равны и не рядом по расположениж
            r=[i for i in q if i!=i6 and i!=i7]  # свободные ручки
            d=[abs(i-i6) for i in r]  # список с вариантами расстояния
            ans+=d.count(min(d))  # ближайшие: 1 или 2 варианта
print(ans)
