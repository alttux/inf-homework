from turtle import *


screensize(2000, 2000)
k = 10
tracer(0)

left(90)

for _ in range(5):
    forward(29*k)
    right(135)
    forward(29*k)
    right(45)

penup()

for x in range(-60, 60):
    for y in range(-60, 60):
        goto(x*k, y*k)
        dot(1, 'red')

done()