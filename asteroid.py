import pygame
from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from logger import log_event
import random


class Asteroid(CircleShape):
    def __init__(self,x,y,radius):
        super().__init__(x,y,radius)
        
    def draw(self,screen):
        pygame.draw.circle(screen,"white",self.position,self.radius,LINE_WIDTH)
        
    def update(self,dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")

        split_angle = random.uniform(20,50)
        new_vector = self.velocity.rotate(split_angle)
        second_vector = self.velocity.rotate(-split_angle)
        new_radius = self.radius - ASTEROID_MIN_RADIUS

        new_Asteroid1 = Asteroid(self.position.x,self.position.y,new_radius)
        new_Asteroid2 = Asteroid(self.position.x,self.position.y,new_radius)

        new_Asteroid1.velocity = new_vector*1.2
        new_Asteroid2.velocity = second_vector*1.2


