from WaterParticle import Particle
from WaterSurface import Surface
from Settings import *
import pygame as pg
import math
import sys

def main():
    pg.init()
    screen = pg.display.set_mode((SCREENWIDTH, SCREENHEIGHT))
    clock = pg.time.Clock()
    surface = Surface()
    running = True

    while running == True:
        for event in pg.event.get():
            if event.type == pg.QUIT:
                running = False

        screen.fill(SCREENCOLOR)

        surface.update()
        surface.draw(screen)

        pg.display.flip()
        clock.tick(FPS)
    pg.quit()
    sys.exit()

if __name__ == "__main__":
    main()