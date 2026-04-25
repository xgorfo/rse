from turtle import *
tracer(0)
k = 15
left(90)
for i in range(6):
    forward(33 * k)
    right(90)
    forward(20 * k)
    right(90)
    up()
    forward(3 * k)
    right(90)
    forward(9 * k)
    left(90)
    down()
for i in range(6):
    forward(24 * k)
    right(90)
    forward(25 * k)
    right(90)
for x in range(-200, 200):
    for y in range(-200, 200):
        goto(x * k, y * k)
        dot(3, 'red')
done()