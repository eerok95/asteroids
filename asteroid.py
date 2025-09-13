from circleshape import CircleShape
import pygame
import random
from constants import ASTEROID_MIN_RADIUS, ASTEROID_MAX_RADIUS
class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
        self.radius = radius
        self.x = x
        self.y = y
    def draw(self, screen):
        pygame.draw.circle(screen, "white", (self.position), self.radius, 2)
    def update(self, dt):
        self.position += self.velocity * dt
        if self.position.x < 0:
            self.position.x = 1280
        elif self.position.x > 1280:
            self.position.x = 0
        if self.position.y < 0:
            self.position.y = 720
        elif self.position.y > 720:
            self.position.y = 0
    def split(self):
        if self.radius <= ASTEROID_MIN_RADIUS:
            self.kill()
            return 
        angle = random.uniform(20, 50)
        velocity1 = self.velocity.rotate(angle)
        velocity2 = self.velocity.rotate(-angle)
        radius = self.radius - ASTEROID_MIN_RADIUS
        asteroid1 = Asteroid(self.position.x, self.position.y, radius)
        asteroid1.velocity = velocity1 * 1.2
        asteroid2 = Asteroid(self.position.x, self.position.y, radius)
        asteroid2.velocity = velocity2 * 1.2
        self.kill()
        return asteroid1, asteroid2
        