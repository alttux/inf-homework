from string import punctuation


text = ''.join(open('10.txt')).strip()
for s in punctuation:
    text =  text.replace(s, ' ')
c  =0
text = text.replace('»', ' ').replace('«', ' ').replace('…', ' ').split()
for i in text:
    if i[0].upper() == 'Я' and i[-1].upper() == 'А':
        print(i)
        c+=1

print(c)