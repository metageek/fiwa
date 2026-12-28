#!/usr/bin/env python3

for i in range(90):
    th = i*4
    degree = th % 360
    if degree > 180:
        degree = 360 - degree
    op1 = ((degree if degree < 180 else 180) / 180)
    op2 = 1.0 - op1
    print(i, th, op1, op2)

