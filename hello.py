from pico2d import *
import math

# 800x600
open_canvas()
loop = True
grass = load_image('grass.png')
character = load_image('character.png')
x, y = 410, 90
cx, cy, r = 400, 300, 200
speed = 20
angle = 0
angle_speed = 0.1
count = 0

while loop:
    clear_canvas_now()
    grass.draw_now(400, 30)
    character.draw_now(x, y)

    if count % 2 == 0:
        if (370 < x < 400 and y == 90):
            count += 1
            angle = 3 * math.pi / 2
            x, y = 400, 90
        elif x < 750 and y == 90:
            x += speed
        elif x >= 750 and y <= 550:
            y += speed
        elif x > 40 and y >= 550:
            x -= speed
        elif x <= 40 and y > 90:
            y -= speed
    else:
        x = cx + r * math.cos(angle)
        y = cy + r * math.sin(angle)
        angle -= angle_speed

        if angle <= -math.pi / 2:
            count += 1
            x, y = 400, 90
            angle = 0

    delay(0.1)

close_canvas()