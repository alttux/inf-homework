from turtle import *

scale = 1
# tracer(0)
penup()
left(90)

right(270)
forward(400 * scale)
right(270)
forward(100 * scale)
right(180)

pendown()
for i in range(10):
    forward(400 * scale)
    right(90)
    forward(400 * scale)
    right(90)
penup()

right(90)
forward(10 * scale)
right(90)
forward(20 * scale)
right(270)

pendown()
for i in range(16):
    forward(700 * scale)
    right(270)
    forward(500 * scale)
    right(270)
penup()

for x in range(-400, 1):
    for y in range(-100, 301):
        setpos(x * scale, y * scale)
        dot(2)

done()
