from Settings import *
import pygame as pg
import math

class Particle:
    def __init__ (self, x, y, velocity):
        self.x = x
        self.y = y
        self.dist = WATERLEVEL-y
        self.velocity = velocity

    def draw(self, surface):
        pg.draw.circle(surface, WHITE, (self.x, self.y), 5)