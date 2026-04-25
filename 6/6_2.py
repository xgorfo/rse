from turtle import *
tracer(0)
left(90)
k = 10
down()
right(315)
for i in range(7):
    forward(16 * k)
    right(45)
    forward(8 * k)
    right(135)
up()
for x in range(-20, 20):
    for y in range(-20, 20):
        goto(x * k, y * k)
        dot(3, 'red')
done()