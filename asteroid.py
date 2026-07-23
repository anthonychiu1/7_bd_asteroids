import pygame
import random

from circleshape import CircleShape
from constants import ASTEROID_MIN_RADIUS, LINE_WIDTH
from logger import log_event


class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
        self.color = "white"

    def draw(self, screen):
        pygame.draw.circle(
            screen, self.color, self.position, self.radius, width=LINE_WIDTH
        )

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        angle = random.uniform(20, 50)
        new_velocities = [self.velocity.rotate(angle), self.velocity.rotate(-angle)]
        new_radius = self.radius - ASTEROID_MIN_RADIUS
        for vel in new_velocities:
            new_asteroid = Asteroid(self.position[0], self.position[1], new_radius)
            new_asteroid.velocity = vel * 1.2
