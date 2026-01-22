import math
from turtle import *

def hearta(s):
    return 15* math.sin(s)**3
def heartb(s) :
    return 12*math.cos(s)-5*\
    math.cos(2*s)-2*\
    math.cos(3*s)-\
    math.cos(4*s)
speed(9000)
bgcolor("black")
for i in range (6000):
    goto(hearta(i)*20, heartb(i)*20)
    for j in range(5):
        color("red")
    goto(0,0)

done()
