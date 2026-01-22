from turtle import *
from colorsys import *

tracer(20)
bgcolor('black')
hideturtle()
left(90)
up()
goto(0, -200)
down()
def draw_branch(length, depth = 0) :
    if length < 5:
        pensize(2)
        color('white')
        dot(5)
        return
    pensize(max(1, int(length / 10)))
    hue = 0.1 + (depth / 10) * 0.3  
    saturation = 1.0
    value = 0.8 - (depth / 20)  
    color(hsv_to_rgb(hue, saturation, value))

    forward(length)

    right(25)
    draw_branch(length * 0.75, depth + 1)

    left(50)
    draw_branch(length * 0.75, depth + 1)

    right(25)
    backward(length)
draw_branch(120)
done()