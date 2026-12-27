#!/usr/bin/env python3

import cairo, itertools, math

(width, height) = (3000, 3000)

with cairo.SVGSurface("outline.svg", width, height) as surface:
    context = cairo.Context(surface)
    context.scale(width, height)
    context.set_line_width(0.01)
    context.arc(0.5, 0.5, 0.49, 0, 2 * math.pi)
    context.stroke()
    context.rectangle(0.26, 0.26, 0.48, 0.48)
    context.move_to(0.5, 0.01)
    context.line_to(0.5, 0.99)
    context.move_to(0.01, 0.5)
    context.line_to(0.99, 0.5)
    context.stroke()
    for (x, y, dx, dy) in [
            (0.26, 0.5, -1, 1),
            (0.5, 0.24, -1, -1),
            (0.74, 0.5, 1, -1),
            (0.5, 0.76, 1, 1),
    ]:
        context.reset_clip()
        context.arc(x, y, 0.24, 0, 2 * math.pi)
        context.stroke()
        context.arc(x, y, 0.24, 0, 2 * math.pi)
        context.clip()
        context.move_to(x, y)
        context.line_to(x + dx, y + dy)
        (dx2, dy2) = (dx, -dy) if y == 0.5 else (-dx, dy)
        context.move_to(x, y)
        context.line_to(x + dx2, y + dy2)

        context.move_to(0.5, 0.5)
        context.line_to(0.5 + dx, 0.5 + dy)
        
        context.stroke()
