import math
import random
from particle import Particle

class Ball:
    def __init__(self, x, y, radius, speed, color, bounce_variation=math.radians(10), num_lifelines=3):
        self.pos = [x, y]
        angle = random.uniform(math.pi/4, 3*math.pi/4)
        self.vel = [speed * math.cos(angle), speed * math.sin(angle)]
        self.radius = radius
        self.color = color
        self.bounce_variation = bounce_variation
        self.lifelines = []
        self.num_lifelines = num_lifelines
        self.dead = False
        self.disintegrate_timer = 0
        self.particles_on_death = []

    def init_lifelines(self, circle_center, circle_radius):
        """Initialize lifelines near the ball's position."""
        self.lifelines = []
        dx = self.pos[0] - circle_center[0]
        dy = self.pos[1] - circle_center[1]
        ball_angle = math.atan2(dy, dx)
        spread = math.radians(10)
        for i in range(self.num_lifelines):
            angle_offset = spread * (i - 1)
            angle = ball_angle + angle_offset
            x_end = circle_center[0] + math.cos(angle) * circle_radius
            y_end = circle_center[1] + math.sin(angle) * circle_radius
            self.lifelines.append((x_end, y_end))

    def add_dynamic_lifelines_on_bounce(self, circle_center, circle_radius, particles):
        """Add new lifelines from hit position with scaling based on current lifelines."""
        dx = self.pos[0] - circle_center[0]
        dy = self.pos[1] - circle_center[1]
        ball_angle = math.atan2(dy, dx)

        # Calculate min angle difference to existing lifelines
        min_angle_diff = math.pi
        for x_end, y_end in self.lifelines:
            line_angle = math.atan2(y_end - circle_center[1], x_end - circle_center[0])
            angle_diff = abs((ball_angle - line_angle + math.pi) % (2*math.pi) - math.pi)
            if angle_diff < min_angle_diff:
                min_angle_diff = angle_diff

        # Base new lifelines based on angle
        if min_angle_diff <= math.pi / 4:
            base_new = 1
        elif min_angle_diff <= 3 * math.pi / 4:
            base_new = 2
        else:
            base_new = 3

        # Scale by current lifelines count
        if len(self.lifelines) > 20:
            scaled_new = 4
        elif len(self.lifelines) > 15:
            scaled_new = 3
        elif len(self.lifelines) > 10:
            scaled_new = 2
        else:
            scaled_new = 1

        new_count = max(base_new, scaled_new)

        spread = math.radians(10)
        for _ in range(new_count):
            angle = ball_angle + random.uniform(-spread, spread)
            x_end = circle_center[0] + math.cos(angle) * circle_radius
            y_end = circle_center[1] + math.sin(angle) * circle_radius
            self.lifelines.append((x_end, y_end))

            # Particle effect for new lifeline
            for _ in range(5):
                particles.append(Particle(self.pos, self.color))

    def update_position(self):
        if not self.dead:
            self.pos[0] += self.vel[0]
            self.pos[1] += self.vel[1]

    def bounce_off_circle(self, circle_center, circle_radius):
        dx = self.pos[0] - circle_center[0]
        dy = self.pos[1] - circle_center[1]
        dist = math.hypot(dx, dy)
        bounced = False
        if dist + self.radius > circle_radius:
            overlap = dist + self.radius - circle_radius
            self.pos[0] -= overlap * (dx/dist)
            self.pos[1] -= overlap * (dy/dist)

            nx, ny = dx/dist, dy/dist
            dot = self.vel[0]*nx + self.vel[1]*ny
            self.vel[0] -= 2*dot*nx
            self.vel[1] -= 2*dot*ny

            theta = random.uniform(-self.bounce_variation, self.bounce_variation)
            cos_t, sin_t = math.cos(theta), math.sin(theta)
            vx, vy = self.vel
            self.vel[0] = vx * cos_t - vy * sin_t
            self.vel[1] = vx * sin_t + vy * cos_t

            bounced = True
        return bounced

    def collide_with_ball(self, other):
        dx = other.pos[0] - self.pos[0]
        dy = other.pos[1] - self.pos[1]
        dist = math.hypot(dx, dy)
        if dist == 0 or self.dead or other.dead:
            return False
        if dist < self.radius + other.radius:
            nx, ny = dx/dist, dy/dist
            p = 2 * (self.vel[0]*nx + self.vel[1]*ny - other.vel[0]*nx - other.vel[1]*ny) / 2
            self.vel[0] -= p * nx
            self.vel[1] -= p * ny
            other.vel[0] += p * nx
            other.vel[1] += p * ny
            overlap = 0.5 * (self.radius + other.radius - dist + 1)
            self.pos[0] -= overlap * nx
            self.pos[1] -= overlap * ny
            other.pos[0] += overlap * nx
            other.pos[1] += overlap * ny
            return True
        return False

    def destroy_other_lifelines(self, other_balls, threshold=5, offset=3):
        for other in other_balls:
            if other == self or other.dead:
                continue
            new_lifelines = []
            for x_end, y_end in other.lifelines:
                x0, y0 = self.pos
                x1, y1 = other.pos
                x2, y2 = x_end, y_end
                px = x2 - x1
                py = y2 - y1
                norm = px*px + py*py
                u = ((x0 - x1)*px + (y0 - y1)*py) / float(norm) if norm != 0 else 0
                u = max(0, min(1, u))
                dx = x1 + u*px - x0
                dy = y1 + u*py - y0
                dist = math.hypot(dx, dy)
                collision_distance = self.radius - offset
                if dist > threshold + collision_distance:
                    new_lifelines.append((x_end, y_end))
            other.lifelines = new_lifelines

    def check_death(self, particles):
        if len(self.lifelines) <= 0 and not self.dead:
            self.dead = True
            # Spawn particles on death
            for _ in range(30):
                particles.append(Particle(self.pos, self.color))
