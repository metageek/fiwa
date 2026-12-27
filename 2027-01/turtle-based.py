#!/usr/bin/env python3

# Attempted to reproduce the inspiration pattern with turtle geometry;
# didn't work out. The circles came out misaligned, possibly because
# they were really 60-sided polygons.

import math
from turtle import *

def circle(r, steps):
    up()
    start=pos()
    forward(r)
    left(90)
    down()
    dth = 360 / steps
    dr = 2 * math.pi * r / steps
    for _ in range(steps):
        forward(dr)
        left(dth)
    up()
    goto(start)
    right(90)
    down()

showturtle()

size=250
circle(size, 60)

for _ in range(4):
    up()
    forward(size/2)
    circle(size/2, 60)
    up()
    back(size/2)
    right(90)

