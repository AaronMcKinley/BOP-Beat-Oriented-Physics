import pygame
import time

class MusicSync:
    def __init__(self, track_path, beat_interval=0.5):
        pygame.mixer.init()
        pygame.mixer.music.load(track_path)

        self.beat_interval = beat_interval
        self.last_beat = time.time()
        self.running = False

        self.beat_triggered = False

    def start(self):
        pygame.mixer.music.play()
        self.running = True

    def update(self):
        self.beat_triggered = False

        if not self.running:
            return

        now = time.time()
        if now - self.last_beat >= self.beat_interval:
            self.last_beat = now
            self.beat_triggered = True
