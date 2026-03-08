from circleshape import CircleShape
import random
from constants import *
import pygame
from logger import log_event
    
class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position = self.position + self.velocity * dt

    def split(self):
        self.kill()
        if ASTEROID_MIN_RADIUS >= self.radius:
            return
        log_event("asteroid_split")
        ra = random.uniform(20, 50)
        nast1 = self.velocity.rotate(ra)
        nast2 = self.velocity.rotate(-ra)
        nradius = self.radius - ASTEROID_MIN_RADIUS
        one = Asteroid(self.position.x, self.position.y, nradius)
        two = Asteroid(self.position.x, self.position.y, nradius)
        one.velocity = nast1 * 1.2
        two.velocity = nast2 * 1.2
        
