from turtle import *
import colorsys

speed(70000)
bgcolor("black")

h = 0

for i in range(16):
    for j in range(8):
        c = colorsys.hsv_to_rgb(h, 1, 1)
        color(c)
        h += 0.005

        for k in range(18):   
            rt(90)
            circle(150 - j * 6, 90)
            lt(90)
            circle(150 - j * 6, 90)

    circle(40, 24)

done()