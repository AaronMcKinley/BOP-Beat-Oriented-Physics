import pygame
import sys
import math
from ball import Ball
from particle import Particle
from game_setup import setup_balls
from music_sync import MusicSync

WIDTH, HEIGHT = 800, 800
FPS = 60
BALL_RADIUS = 25
BALL_SPEED = 3
BOUNCE_VARIATION = math.radians(10)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT), pygame.RESIZABLE)
clock = pygame.time.Clock()
circle_center = (WIDTH // 2, HEIGHT // 2)
circle_radius = int(min(WIDTH, HEIGHT) * 0.45)

NUM_BALLS = int(input("Enter number of balls (1-10): "))
balls = setup_balls(NUM_BALLS, circle_center, circle_radius, BALL_RADIUS, BALL_SPEED, BOUNCE_VARIATION)
particles = []

# Music
music = MusicSync("assets/cradles.mp3")
music.start()

running = True
winner_announced = False

while running:
    dt = 1 / FPS
    clock.tick(FPS)
    screen.fill(BLACK)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.VIDEORESIZE:
            WIDTH, HEIGHT = event.w, event.h
            screen = pygame.display.set_mode((WIDTH, HEIGHT), pygame.RESIZABLE)
            circle_radius = int(min(WIDTH, HEIGHT) * 0.45)
            circle_center = (WIDTH // 2, HEIGHT // 2)
            for ball in balls:
                ball.init_lifelines(circle_center, circle_radius)

    # Draw outer circle
    pygame.draw.circle(screen, WHITE, circle_center, circle_radius, 4)
    pygame.draw.circle(screen, BLACK, circle_center, circle_radius - 4)

    # Update balls
    for ball in balls:
        bounced = ball.bounce_off_circle(circle_center, circle_radius)
        ball.update_position()
        if bounced:
            ball.add_dynamic_lifelines_on_bounce(circle_center, circle_radius, particles)

    # Ball collisions
    for i in range(len(balls)):
        for j in range(i + 1, len(balls)):
            collided = balls[i].collide_with_ball(balls[j])
            if collided:
                balls[i].add_dynamic_lifelines_on_bounce(circle_center, circle_radius, particles)
                balls[j].add_dynamic_lifelines_on_bounce(circle_center, circle_radius, particles)

    # Lifeline destruction & death
    for ball in balls:
        ball.destroy_other_lifelines(balls)
        ball.check_death(particles)

    # Update & draw particles
    for p in particles[:]:
        p.update()
        p.draw(screen)
        if p.life <= 0:
            particles.remove(p)


    # Draw balls and lifelines
    for ball in balls:
        for x_end, y_end in ball.lifelines:
            pygame.draw.line(screen, ball.color, (int(ball.pos[0]), int(ball.pos[1])), (int(x_end), int(y_end)), 2)
        if not ball.dead:
            pygame.draw.circle(screen, ball.color, (int(ball.pos[0]), int(ball.pos[1])), ball.radius, 3)
            pygame.draw.circle(screen, BLACK, (int(ball.pos[0]), int(ball.pos[1])), ball.radius - 3)

    # Remove fully disintegrated balls
    balls = [b for b in balls if not b.dead or b.particles_on_death]

    # Winner
    if len(balls) == 1 and not winner_announced:
        print(f"Winner: {balls[0].color}")
        winner_announced = True

    pygame.display.flip()

pygame.quit()
sys.exit()
