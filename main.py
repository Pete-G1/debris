import pygame
from constants import *
from player import *
from asteroid import *
from asteroidfield import *
import sys
from circleshape import *

updatable = pygame.sprite.Group()
drawable = pygame.sprite.Group()
asteroids = pygame.sprite.Group()
shots = pygame.sprite.Group()


Asteroid.containers = (asteroids, updatable, drawable)
Player.containers = (updatable, drawable)
AsteroidField.containers = (updatable)
Shot.containers = (shots, updatable, drawable)


def main():
    pygame.init()
    clock = pygame.time.Clock()
    dt = 0
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    asteroid_field = AsteroidField()
    print("Starting Asteroids!")
    print("Screen width: 1280")
    print("Screen height: 720")

    
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill((0,0,0))
        for i in drawable:
            i.draw(screen)
        pygame.display.flip()
        dt = clock.tick(60)/1000
        updatable.update(dt)
        for asteroid in asteroids:
           if player.collision_check(asteroid):
               print("Game over!")
               sys.exit(0)
           for shot in shots:
                if shot.collision_check(asteroid):
                    print("Collision Detected!")
                    shot.kill()
                    asteroid.split(asteroid_field)
                    



if __name__ == "__main__":
    main()
