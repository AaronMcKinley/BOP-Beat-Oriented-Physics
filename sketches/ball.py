import math
import random

COLOR_NAMES = {
    (57, 255, 20): "Lime",
    (0, 255, 255): "Cyan",
    (255, 20, 147): "Pink",
    (255, 255, 0): "Yellow",
    (255, 140, 0): "Orange",
    (0, 255, 127): "SpringGreen",
    (138, 43, 226): "BlueViolet",
    (255, 105, 180): "HotPink",
    (0, 191, 255): "DeepSkyBlue",
    (127, 255, 212): "Aquamarine",
}

class Ball:
    def __init__(self, x, y, radius, speed, color, bounce_variation=math.radians(10), num_lifelines=3):
        self.pos = [x, y]
        angle = random.uniform(math.pi/4, 3*math.pi/4)
        self.vel = [speed * math.cos(angle), speed * math.sin(angle)]
        self.radius = radius
        self.color = color
        self.name = COLOR_NAMES.get(color, str(color))
        self.bounce_variation = bounce_variation
        self.lifelines = []
        self.num_lifelines = num_lifelines

        # Stats
        self.lifelines_created = 0
        self.lifelines_cut = 0
        self.kills = 0
        self.bounces = 0
        self.max_bounce_angle = -math.pi
        self.min_bounce_angle = math.pi
        self.avg_lifeline_length = 0

    def init_lifelines(self, circle_center, circle_radius):
        """Initialize lifelines evenly spread around ball pointing to circle edge"""
        self.lifelines = []
        dx = self.pos[0] - circle_center[0]
        dy = self.pos[1] - circle_center[1]
        ball_angle = math.atan2(dy, dx)
        spread = math.radians(15)
        for i in range(self.num_lifelines):
            angle_offset = spread * (i - (self.num_lifelines-1)/2)
            angle = ball_angle + angle_offset
            x_end = circle_center[0] + math.cos(angle) * circle_radius
            y_end = circle_center[1] + math.sin(angle) * circle_radius
            self.lifelines.append((x_end, y_end))
            self.lifelines_created += 1

    def update_avg_lifeline_length(self):
        if self.lifelines:
            total_len = sum(math.hypot(x_end - self.pos[0], y_end - self.pos[1]) for x_end, y_end in self.lifelines)
            self.avg_lifeline_length = total_len / len(self.lifelines)

    def add_dynamic_lifelines_on_bounce(self, circle_center, circle_radius, hit_pos=None):
        """Deterministic snowball lifelines based on current lifelines and nearest gap"""
        if hit_pos is None:
            hit_pos = self.pos

        dx = hit_pos[0] - circle_center[0]
        dy = hit_pos[1] - circle_center[1]
        ball_angle = math.atan2(dy, dx)

        # Compute min angular distance to existing lifelines
        min_angle_diff = math.pi
        for x_end, y_end in self.lifelines:
            line_angle = math.atan2(y_end - circle_center[1], x_end - circle_center[0])
            angle_diff = abs((ball_angle - line_angle + math.pi) % (2*math.pi) - math.pi)
            if angle_diff < min_angle_diff:
                min_angle_diff = angle_diff

        # Snowball effect: scale min/max based on current lifelines
        base_min = 2
        base_max = 3
        growth_factor = max(0, self.num_lifelines - 10)/10  # slow start until 10 lifelines
        min_new = base_min + growth_factor**1.5
        max_new = base_max + growth_factor**1.5

        # Gap factor: max gap for max_new = 90° (pi/2 radians)
        max_gap_for_max = math.pi / 2
        distance_factor = min(min_angle_diff / max_gap_for_max, 1.0)

        # Deterministic number of new lifelines
        num_new = int(round(min_new + distance_factor * (max_new - min_new)))

        # Add lifelines evenly around hit angle
        spread = math.radians(10)
        for i in range(num_new):
            if num_new > 1:
                offset = spread * (i - (num_new-1)/2)
            else:
                offset = 0
            angle = ball_angle + offset
            x_end = circle_center[0] + math.cos(angle) * circle_radius
            y_end = circle_center[1] + math.sin(angle) * circle_radius
            self.lifelines.append((x_end, y_end))
            self.lifelines_created += 1

    def update_position(self):
        self.pos[0] += self.vel[0]
        self.pos[1] += self.vel[1]

    def bounce_off_circle(self, circle_center, circle_radius):
        dx = self.pos[0] - circle_center[0]
        dy = self.pos[1] - circle_center[1]
        dist = math.hypot(dx, dy)
        if dist + self.radius > circle_radius:
            overlap = dist + self.radius - circle_radius
            self.pos[0] -= overlap * (dx/dist)
            self.pos[1] -= overlap * (dy/dist)

            # Reflect velocity
            nx, ny = dx/dist, dy/dist
            dot = self.vel[0]*nx + self.vel[1]*ny
            self.vel[0] -= 2*dot*nx
            self.vel[1] -= 2*dot*ny

            # Small angle variation
            theta = random.uniform(-self.bounce_variation, self.bounce_variation)
            cos_t, sin_t = math.cos(theta), math.sin(theta)
            vx, vy = self.vel
            self.vel[0] = vx * cos_t - vy * sin_t
            self.vel[1] = vx * sin_t + vy * cos_t

            self.bounces += 1

            # Add lifelines deterministically
            self.add_dynamic_lifelines_on_bounce(circle_center, circle_radius, hit_pos=self.pos)

    def collide_with_ball(self, other):
        dx = other.pos[0] - self.pos[0]
        dy = other.pos[1] - self.pos[1]
        dist = math.hypot(dx, dy)
        if dist == 0:
            return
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

    def destroy_other_lifelines(self, other_balls, threshold=5, offset=3):
        """Destroy lifelines of other balls if this ball hits them (slightly before edge)"""
        for other in other_balls:
            if other == self:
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
                else:
                    self.lifelines_cut += 1
                    other.lifelines_cut += 1
            if len(new_lifelines) < len(other.lifelines):
                self.kills += 1
            other.lifelines = new_lifelines
