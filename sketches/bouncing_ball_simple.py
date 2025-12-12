import pygame
import sys
import math
import random

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
NEON_COLORS = [
    (57, 255, 20),   # Neon Green
    (0, 255, 255),   # Cyan
    (255, 20, 147),  # Neon Pink
    (255, 255, 0),   # Neon Yellow
]

# Ball parameters
ball_radius = 40
speed = 3
bounce_variation = math.radians(10)  # ±10 degrees

# Initialize pygame
pygame.init()
WIDTH, HEIGHT = 800, 800
screen = pygame.display.set_mode((WIDTH, HEIGHT), pygame.RESIZABLE)
clock = pygame.time.Clock()
FPS = 60

def update_circle_radius():
    return int(min(WIDTH, HEIGHT) * 0.45)

def create_ball():
    # Random starting angle
    angle = random.uniform(math.pi/4, 3*math.pi/4)
    vel = [speed * math.cos(angle), speed * math.sin(angle)]
    pos = [WIDTH//2, HEIGHT//2]
    color = random.choice(NEON_COLORS)
    return {"pos": pos, "vel": vel, "color": color}

# Create two balls
balls = [create_ball(), create_ball()]

circle_center = (WIDTH//2, HEIGHT//2)
circle_radius = update_circle_radius()

running = True
while running:
    clock.tick(FPS)
    screen.fill(BLACK)

    # Handle events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.VIDEORESIZE:
            WIDTH, HEIGHT = event.w, event.h
            screen = pygame.display.set_mode((WIDTH, HEIGHT), pygame.RESIZABLE)
            circle_radius = update_circle_radius()
            circle_center = (WIDTH//2, HEIGHT//2)
            # Reset balls to center
            for ball in balls:
                ball["pos"] = [WIDTH//2, HEIGHT//2]

    # Draw circle
    pygame.draw.circle(screen, WHITE, circle_center, circle_radius, 4)

    # Update and draw balls
    for ball in balls:
        # Update position
        ball["pos"][0] += ball["vel"][0]
        ball["pos"][1] += ball["vel"][1]

        # Check collision with circle
        dx = ball["pos"][0] - circle_center[0]
        dy = ball["pos"][1] - circle_center[1]
        dist = math.hypot(dx, dy)
        if dist + ball_radius > circle_radius:
            # Move ball back to edge
            overlap = dist + ball_radius - circle_radius
            ball["pos"][0] -= overlap * (dx/dist)
            ball["pos"][1] -= overlap * (dy/dist)
            # Reflect velocity
            nx, ny = dx/dist, dy/dist
            dot = ball["vel"][0]*nx + ball["vel"][1]*ny
            ball["vel"][0] -= 2*dot*nx
            ball["vel"][1] -= 2*dot*ny
            # Small angle variation ±10°
            theta = random.uniform(-bounce_variation, bounce_variation)
            cos_t, sin_t = math.cos(theta), math.sin(theta)
            vx, vy = ball["vel"]
            ball["vel"][0] = vx * cos_t - vy * sin_t
            ball["vel"][1] = vx * sin_t + vy * cos_t

        # Draw ball
        pygame.draw.circle(screen, ball["color"], (int(ball["pos"][0]), int(ball["pos"][1])), ball_radius)

    pygame.display.flip()

pygame.quit()
sys.exit()
