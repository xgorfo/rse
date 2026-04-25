from turtle import *
tracer(0)
left(90)
k = 7
down()
for i in range(2):
    forward(k * 80)
    right(120)
right(270)
forward(k * 25)
right(90)
forward(k * 80)
right(90)
forward(k * 25)
right(30)
forward(k * 51)
up()
for x in range(-50, 70):
    for y in range(-40, 100):
        goto(x * k + 100, y * k)
        dot(3, 'red')
done()