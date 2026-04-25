from turtle import *
tracer(0)
k = 20
left(90)
down()
right(315)
for i in range(7):
    forward(k * 16)
    right(45)
    forward(k * 8)
    right(135)
up()
for x in range(-20, 20):
    for y in range(-20, 20):
        goto(x * k, y * k)
        dot(3, 'red')
done()