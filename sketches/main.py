import pygame
import sys
import math
from game_setup import init_pygame, create_balls
from stats import export_stats
from music_sync import MusicSync

# ----------------------------
WIDTH, HEIGHT = 800, 800
FPS = 60

BLACK = (0, 0, 0)
WHITE = (255, 255, 255)

# ----------------------------
# MUSIC (drag-and-drop a file into your folder and set the filename here)
MUSIC_FILE = "music.mp3"   # ← change to your file
BEAT_INTERVAL = 0.5        # simulated beats (seconds per beat)
SPEED_MULTIPLIER = 1.05    # how much the beat speeds up the balls

# ----------------------------
# INPUT: choose number of balls
NUM_BALLS = 0
while True:
    try:
        NUM_BALLS = int(input("Enter number of balls: "))
        if NUM_BALLS < 1:
            raise ValueError
        break
    except ValueError:
        print("Invalid number.\n")

# ----------------------------
# INIT
screen, clock = init_pygame(WIDTH, HEIGHT)

circle_center = (WIDTH // 2, HEIGHT // 2)
circle_radius = int(min(WIDTH, HEIGHT) * 0.45)

balls = create_balls(
    NUM_BALLS,
    circle_center,
    circle_radius,
    ball_radius=40,
    ball_speed=3,
    bounce_variation=math.radians(10)
)

# ----------------------------
# MUSIC SYNC INITIALIZATION
music = MusicSync(
    track_path=MUSIC_FILE,
    beat_interval=BEAT_INTERVAL,
    speed_multiplier=SPEED_MULTIPLIER,
    pulse_duration=0.15
)
music.start()

# ----------------------------
# MAIN LOOP
running = True
winner_announced = False

while running:
    clock.tick(FPS)
    screen.fill(BLACK)

    # ----------------------------------- EVENTS -----------------------------------
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        elif event.type == pygame.VIDEORESIZE:
            # handle window resizing
            WIDTH, HEIGHT = event.w, event.h
            screen = pygame.display.set_mode((WIDTH, HEIGHT), pygame.RESIZABLE)
            circle_radius = int(min(WIDTH, HEIGHT) * 0.45)
            circle_center = (WIDTH // 2, HEIGHT // 2)

            # reinitialize lifelines + repositioning on resize
            for ball in balls:
                ball.init_lifelines(circle_center, circle_radius)

    # ---------------------------------- UPDATE -----------------------------------
    # motion + wall collisions
    for ball in balls:
        ball.update_position()
        ball.bounce_off_circle(circle_center, circle_radius)

    # ball-ball collisions
    for i in range(len(balls)):
        for j in range(i + 1, len(balls)):
            balls[i].collide_with_ball(balls[j])

    # lifeline destruction + stats
    for ball in balls:
        ball.destroy_other_lifelines(balls, threshold=5, offset=3)
        ball.update_avg_lifeline_length()

    # remove balls that have lost all their lifelines
    balls = [ball for ball in balls if len(ball.lifelines) > 0]

    # winner detection
    if len(balls) == 1 and not winner_announced:
        winner_announced = True

    # ---------------------------------- MUSIC -----------------------------------
    music.update(balls)

    # ------------------------------------ DRAW -----------------------------------
    pygame.draw.circle(screen, WHITE, circle_center, circle_radius, 4)

    for ball in balls:
        # pulse effect on beat
        if getattr(ball, "pulse_active", False):
            color = tuple(min(255, c + 50) for c in ball.color)
        else:
            color = ball.color

        # draw lifelines
        for x_end, y_end in ball.lifelines:
            pygame.draw.line(
                screen,
                color,
                (int(ball.pos[0]), int(ball.pos[1])),
                (int(x_end), int(y_end)),
                2
            )

        # draw ball
        pygame.draw.circle(screen, color, (int(ball.pos[0]), int(ball.pos[1])), ball.radius)

    pygame.display.flip()

# ---------------------------------- STATS EXPORT -----------------------------------
export_stats(balls)

pygame.quit()
sys.exit()
