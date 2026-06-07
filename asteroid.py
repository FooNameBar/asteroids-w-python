import pygame
import random

from circleshape import CircleShape,LINE_WIDTH
from constants import ASTEROID_MIN_RADIUS
from logger import log_event

class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x,y,radius)

    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt: float) -> None:
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return

        log_event("asteroid_split")

        rnd_angle = random.uniform(20, 50)
        new_asteroid_one_velocity = self.velocity.rotate(rnd_angle)
        new_asteroid_two_velocity = self.velocity.rotate(-rnd_angle)
        new_radius = self.radius - ASTEROID_MIN_RADIUS
        x, y = self.position.x, self.position.y

        asteroid_one = Asteroid(x, y, new_radius)
        asteroid_one.velocity = new_asteroid_one_velocity * 1.2
        asteroid_two = Asteroid(x, y, new_radius)
        asteroid_two.velocity = new_asteroid_two_velocity * 1.2
