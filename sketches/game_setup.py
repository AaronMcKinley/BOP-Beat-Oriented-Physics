import pygame
import math
import random
from ball import Ball

NEON_COLORS = [
    (57, 255, 20), (0, 255, 255), (255, 20, 147),
    (255, 255, 0), (255, 140, 0), (0, 255, 127),
    (138, 43, 226), (255, 105, 180), (0, 191, 255),
    (127, 255, 212)
]

def init_pygame(width=800, height=800):
    pygame.init()
    screen = pygame.display.set_mode((width, height), pygame.RESIZABLE)
    clock = pygame.time.Clock()
    return screen, clock

def create_balls(num_balls, circle_center, circle_radius, ball_radius=40, ball_speed=3, bounce_variation=math.radians(10)):
    balls = []
    angle_step = 2 * math.pi / num_balls
    available_colors = NEON_COLORS.copy()
    random.shuffle(available_colors)
    for i in range(num_balls):
        angle = i * angle_step
        x = circle_center[0] + math.cos(angle) * circle_radius
        y = circle_center[1] + math.sin(angle) * circle_radius
        color = available_colors.pop()
        start_angle = angle + math.pi + random.uniform(-bounce_variation, bounce_variation)
        vel = [ball_speed * math.cos(start_angle), ball_speed * math.sin(start_angle)]
        ball = Ball(x, y, ball_radius, ball_speed, color)
        ball.vel = vel
        ball.init_lifelines(circle_center, circle_radius)
        balls.append(ball)
    return balls
