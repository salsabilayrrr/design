import turtle as tur
import colorsys as cs
import math

tur.setup(800,800)
tur.speed(0)
tur.tracer(150)
tur.bgcolor('black')
tur.hideturtle()

def draw_petal(radius, angle):
    tur.circle(radius, angle)
    tur.left(180 - angle)
    tur.circle(radius, angle)
    tur.left(180 - angle)

jumlah_lapisan = 12
kelopak_per_lapis = 40

for lapisan in range(jumlah_lapisan):
    radius_kelopak = 50 + (lapisan * 15) 
    tur.width(1 + lapisan / 4)

    for i in range(kelopak_per_lapis):
        hue = i / kelopak_per_lapis 
        sat = 1.0 
        val = (lapisan + 1) / jumlah_lapisan
        color = cs.hsv_to_rgb(hue, sat, val)
        tur.pencolor(color)
        draw_petal(radius_kelopak, 60) 
        tur.left(360 / kelopak_per_lapis)
    tur.right(360 / kelopak_per_lapis / 2)

tur.exitonclick()