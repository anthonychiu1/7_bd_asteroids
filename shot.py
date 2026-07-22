import pygame

from circleshape import CircleShape
from constants import LINE_WIDTH, PLAYER_SHOOT_SPEED, SHOT_RADIUS


class Shot(CircleShape):
    def __init__(self, x: float, y: float) -> None:
        super().__init__(x, y, SHOT_RADIUS)
        self.color = "white"

    def draw(self, screen):
        pygame.draw.circle(
            screen, self.color, self.position, self.radius, width=LINE_WIDTH
        )

    def update(self, dt):
        self.position += self.velocity * dt
