from turtle import *

tracer(0)
left(90)
k = 20
screensize(2000, 2000)


for _ in range(4):
    forward(6*k)
    right(90)
    forward(6*k)
    left(90)
    forward(6*k)
    right(90)

penup()

for x in range(-30, 30):
    for y in range(-30, 30):
        goto(x*k, y*k)
        dot(2, 'red')


done()
