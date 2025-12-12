import pygame
import time

class MusicSync:
    def __init__(self, track_path, beat_interval=0.5, speed_multiplier=1.05, pulse_duration=0.2):
        """
        track_path: path to your mp3/wav file
        beat_interval: seconds per beat (simulated)
        speed_multiplier: how much to speed up balls per beat
        pulse_duration: how long the lifeline pulse lasts (seconds)
        """
        pygame.mixer.init()
        pygame.mixer.music.load(track_path)
        self.beat_interval = beat_interval
        self.speed_multiplier = speed_multiplier
        self.pulse_duration = pulse_duration
        self.last_beat = time.time()
        self.running = False
        self.pulse_timer = 0

    def start(self):
        pygame.mixer.music.play()
        self.running = True

    def stop(self):
        pygame.mixer.music.stop()
        self.running = False

    def update(self, balls):
        """Call every frame in main loop"""
        if not self.running:
            return

        now = time.time()

        # Check for beat
        if now - self.last_beat >= self.beat_interval:
            self.last_beat = now
            self.pulse_timer = self.pulse_duration
            # Apply effects per beat
            for ball in balls:
                ball.vel[0] *= self.speed_multiplier
                ball.vel[1] *= self.speed_multiplier
                ball.pulse_active = True  # handle in main drawing

        # Decrease pulse timer
        if self.pulse_timer > 0:
            self.pulse_timer -= 1 / 60  # assuming 60 FPS
        else:
            for ball in balls:
                ball.pulse_active = False
