import math
import random
from ball import Ball

NEON_COLORS = [
    (255, 0, 255),   # magenta
    (0, 255, 255),   # cyan
    (0, 255, 0),     # lime
    (255, 255, 0),   # yellow
    (255, 0, 0),     # red
    (0, 0, 255),     # blue
    (255, 128, 0),   # orange
    (128, 0, 255),   # purple
    (0, 255, 128),   # teal
    (255, 255, 255), # white
]

def setup_balls(num_balls, circle_center, circle_radius, radius, speed, bounce_variation):
    colors = random.sample(NEON_COLORS, num_balls)
    balls = []
    for i in range(num_balls):
        angle = 2 * 3.1415 * i / num_balls
        x = circle_center[0] + circle_radius * 0.8 * math.cos(angle)
        y = circle_center[1] + circle_radius * 0.8 * math.sin(angle)
        ball = Ball(x, y, radius, speed, colors[i], bounce_variation)
        ball.init_lifelines(circle_center, circle_radius)
        balls.append(ball)
    return balls
