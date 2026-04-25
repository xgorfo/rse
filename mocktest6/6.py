from turtle import *
tracer(0)
left(90)
k = 15
down()
right(173)
for i in range(200):
    forward(k)
    left(30)
up()
for x in range(-20, 20):
    for y in range(-20, 20):
        goto(x * k, y * k)
        dot(3,'red')
done()