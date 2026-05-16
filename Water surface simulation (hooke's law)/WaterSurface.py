from WaterParticle import Particle
from random import randint
from Settings import *
import pygame as pg
import math

class Surface:
    def __init__ (self):
        self.particles = [Particle(x*PARTICLE_DIST, WATERLEVEL, 0) for x in range(1, PARTICLE_COUNT+1)]
        self.mouse_pressing = False

    def update(self):
        mouse_x, mouse_y = pg.mouse.get_pos()
        mouse_pressed = pg.mouse.get_pressed()
        

        # Check if mouse is being pressed and not already pressing
        if mouse_pressed[0] and not self.mouse_pressing:
            self.mouse_pressing = True
            for x in range(0, PARTICLE_COUNT): # Check which particle is being clicked

                # If mouse is close enough to particle, begin propagation with origin at that particle
                if abs(mouse_x - self.particles[x].x) < 20 and abs(mouse_y - self.particles[x].y) < 20:
                    for i in range(x+1, PARTICLE_COUNT): # Propagate to the right
                        distance = abs(x - i)
                        self.particles[i].velocity += impact_distortion * Propagation_damping ** distance

                    for i in range(x, -1, -1): # Propagate to the left
                        distance = abs(x - i)
                        if distance == 0:
                            self.particles[i].velocity += impact_distortion
                        else:
                            self.particles[i].velocity += impact_distortion * Propagation_damping ** distance
        if not mouse_pressed[0]: # Reset mouse if not pressing
            self.mouse_pressing = False
                    

        # Update particle positions based on velocity and acceleration
        for particle in self.particles:
            particle.dist = WATERLEVEL-particle.y

            acceleration = particle.dist * PARTICLE_ACCELERATION
            particle.velocity += acceleration
            particle.velocity *= 0.98
            particle.y += particle.velocity


        # Horizontal wave propagation (FABRIK-like)
        spread = 0.02   # strength of horizontal wave spread
        for i in range(PARTICLE_COUNT): # propagate waves horizontally
            if i > 0:
                delta = spread * (self.particles[i].y - self.particles[i-1].y) # difference in height between this particle and the one to the left (portion of the height difference to apply)
                self.particles[i-1].velocity += delta # if this particle is higher than the one to the left, it will pull it up, and if it's lower, it will pull it down
                self.particles[i].velocity -= delta # equal and opposite reaction

            if i < PARTICLE_COUNT-1:
                delta = spread * (self.particles[i].y - self.particles[i+1].y) # difference in height between this particle and the one to the right (portion of the height difference to apply)
                self.particles[i+1].velocity += delta # if this particle is higher than the one to the right, it will pull it up, and if it's lower, it will pull it down
                self.particles[i].velocity -= delta # equal and opposite reaction

            # Kinda like FABRIK actually


    def draw(self, surface):
        for particle in range(0, PARTICLE_COUNT-1):
            #self.particles[particle].draw(surface)
            pg.draw.polygon(surface, (100, 100, 200), [(self.particles[particle].x, self.particles[particle].y-2), (self.particles[particle+1].x, self.particles[particle+1].y-2), (self.particles[particle+1].x, SCREENHEIGHT), (self.particles[particle].x, SCREENHEIGHT)])
            pg.draw.polygon(surface, (20, 20, 40), [(self.particles[particle].x, self.particles[particle].y), (self.particles[particle+1].x, self.particles[particle+1].y), (self.particles[particle+1].x, SCREENHEIGHT), (self.particles[particle].x, SCREENHEIGHT)])
            pg.draw.line(surface, WHITE, (self.particles[particle].x, self.particles[particle].y), (self.particles[particle+1].x, self.particles[particle+1].y), 2)


# WHAT I'VE LEARNED FROM THIS PROJECT SO FAR:
# - Implementing wave propagation using a FABRIK-like method works surprisingly well for this kind of simulation, and is much easier to implement than a more physically accurate method. It also allows for some interesting effects like wave interference and reflection.
# - The impact distortion and propagation damping settings have a huge effect on the behavior of the waves, and can be tweaked to create different types of water surfaces (calm, choppy, etc.)
# implementation of FABRIK-like:
# for each particle:
#   calculate the difference in height between this particle and the one to the left, and apply a portion of that difference to the left particle's velocity (if this particle is higher, it will pull the left particle up, and if it's lower, it will pull it down)
#   calculate the difference in height between this particle and the one to the right, and apply a portion of that difference to the right particle's velocity (if this particle is higher, it will pull the right particle up, and if it's lower, it will pull it down)
#   apply equal and opposite reactions to this particle's velocity for both left and right interactions
# This creates a wave propagation effect where waves spread out horizontally across the surface.