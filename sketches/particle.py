import pygame
import random

class Particle:
    def __init__(self, pos, color):
        self.pos = [pos[0], pos[1]]
        self.vel = [
            random.uniform(-2.5, 2.5),
            random.uniform(-2.5, 2.5)
        ]
        self.life = random.randint(20, 40)
        self.radius = random.randint(1, 3)
        self.color = color

    def update(self):
        # Move the particle
        self.pos[0] += self.vel[0]
        self.pos[1] += self.vel[1]

        # Decrease life
        self.life -= 1

        # Return True if still alive
        return self.life > 0

    def draw(self, screen):
        if self.life > 0:
            alpha = max(0, min(255, self.life * 6))
            surf = pygame.Surface((self.radius*2, self.radius*2), pygame.SRCALPHA)
            pygame.draw.circle(
                surf,
                (*self.color, alpha),
                (self.radius, self.radius),
                self.radius
            )
            screen.blit(
                surf,
                (int(self.pos[0] - self.radius), int(self.pos[1] - self.radius))
            )
