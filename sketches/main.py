import pygame
import sys
import math
import random
from ball import Ball

# ----------------------------
WIDTH, HEIGHT = 800, 800
FPS = 60
BALL_RADIUS = 40
BALL_SPEED = 3
BOUNCE_VARIATION = math.radians(10)

NEON_COLORS = [
    (57, 255, 20),
    (0, 255, 255),
    (255, 20, 147),
    (255, 255, 0),
    (255, 140, 0),
    (0, 255, 127),
    (138, 43, 226),
    (255, 105, 180),
    (0, 191, 255),
    (127, 255, 212),
]

# ----------------------------
NUM_BALLS = 0
while True:
    try:
        NUM_BALLS = int(input(f"Enter number of balls (max {len(NEON_COLORS)}): "))
        if NUM_BALLS < 1 or NUM_BALLS > len(NEON_COLORS):
            raise ValueError
        break
    except ValueError:
        print("Invalid input. Enter 1 to", len(NEON_COLORS))

# ----------------------------
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT), pygame.RESIZABLE)
clock = pygame.time.Clock()
circle_center = (WIDTH//2, HEIGHT//2)
circle_radius = int(min(WIDTH, HEIGHT) * 0.45)

# ----------------------------
balls = []
angle_step = 2 * math.pi / NUM_BALLS
available_colors = NEON_COLORS.copy()
random.shuffle(available_colors)

for i in range(NUM_BALLS):
    angle = i * angle_step
    x = circle_center[0] + math.cos(angle) * circle_radius
    y = circle_center[1] + math.sin(angle) * circle_radius
    color = available_colors.pop()
    start_angle = angle + math.pi + random.uniform(-BOUNCE_VARIATION, BOUNCE_VARIATION)
    vel = [BALL_SPEED * math.cos(start_angle), BALL_SPEED * math.sin(start_angle)]
    ball = Ball(x, y, BALL_RADIUS, BALL_SPEED, color)
    ball.vel = vel
    ball.init_lifelines(circle_center, circle_radius)
    balls.append(ball)

# ----------------------------
running = True
while running:
    clock.tick(FPS)
    screen.fill(BLACK)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.VIDEORESIZE:
            WIDTH, HEIGHT = event.w, event.h
            screen = pygame.display.set_mode((WIDTH, HEIGHT), pygame.RESIZABLE)
            circle_radius = int(min(WIDTH, HEIGHT) * 0.45)
            circle_center = (WIDTH//2, HEIGHT//2)
            for i, ball in enumerate(balls):
                angle = i * angle_step
                ball.pos = [circle_center[0] + math.cos(angle) * circle_radius,
                            circle_center[1] + math.sin(angle) * circle_radius]
                ball.init_lifelines(circle_center, circle_radius)

    pygame.draw.circle(screen, WHITE, circle_center, circle_radius, 4)

    for ball in balls:
        ball.update_position()
        ball.bounce_off_circle(circle_center, circle_radius)

    for i in range(len(balls)):
        for j in range(i+1, len(balls)):
            balls[i].collide_with_ball(balls[j])

    # Destroy lifelines when hitting other balls
    for ball in balls:
        ball.destroy_other_lifelines(balls, threshold=8)

    for ball in balls:
        for x_end, y_end in ball.lifelines:
            pygame.draw.line(screen, ball.color, (int(ball.pos[0]), int(ball.pos[1])), (int(x_end), int(y_end)), 2)

    for ball in balls:
        pygame.draw.circle(screen, ball.color, (int(ball.pos[0]), int(ball.pos[1])), ball.radius)

    pygame.display.flip()

pygame.quit()
sys.exit()
