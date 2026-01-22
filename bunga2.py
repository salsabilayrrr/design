import turtle as tr
import colorsys

s =  tr.Screen()

tr.setup(800, 800)
s.bgcolor('#262626')
tr.pencolor('#540d6e')
tr.speed(0)
tr.tracer(100)
tr.hideturtle()

def get_colors(n):
    hue = n/200
    rgb = colorsys.hsv_to_rgb(hue, 1, 1)
    return rgb

for i in range (6):
    for n in range(160):
        tr.color(get_colors(n))
        tr.pensize(n // 50 + 1)
        tr.circle(180 - n, 90)
        tr.left(100) 
        tr.circle(180 - n, 90)
        tr.left(10)
    tr.right(60)
s.exitonclick()