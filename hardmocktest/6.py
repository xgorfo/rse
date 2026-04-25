from turtle import *
tracer(0)
k = 17
left(90)
down()
for i in range(12):
    forward(k * 16)
    right(90)
    forward(k * 24)
    right(90)
up()
right(90)
forward(k * 4)
right(90)
forward(k * 8)
right(90)
down()
for i in range(10):
    forward(k * 28)
    right(90)
    forward(k * 12)
    right(90)
up()
for x in range(-40, 40):
    for y in range(-40, 40):
        goto(x * k, y * k)
        dot(3, 'red')
done()