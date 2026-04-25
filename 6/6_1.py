from turtle import *
tracer(0)
left(90)
down()
k = 7
right(180)
for i in range(9):
    forward(k * 75)
    left(90)
    forward(k * 134)
    left(90)
up()
forward(k * 23)
left(90)
forward(k * 37)
right(90)
down()
for i in range(9):
    forward(k * 157)
    right(90)
    forward(k * 111)
    right(90)
up()
for x in range(-70, 100):
    for y in range(-60, 60):
        goto(x * k + 250, y * k)
        dot(3, 'red')
done()