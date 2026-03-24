import pygame
import sys
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shots import Shots
from constants import SCREEN_WIDTH,SCREEN_HEIGHT
from logger import log_state, log_event
def main():
    pygame.init()

    clock = pygame.time.Clock()
    dt = 0

    screen = pygame.display.set_mode((SCREEN_WIDTH,SCREEN_HEIGHT))
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}\n")

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    Player.containers = (updatable,drawable)
    Asteroid.containers = (asteroids,updatable,drawable)
    AsteroidField.containers = (updatable,)
    Shots.containers = (shots, drawable, updatable)

    new_asteroid = AsteroidField()

    new_player = Player(SCREEN_WIDTH/2,SCREEN_HEIGHT/2)

    while True:
        log_state()
        updatable.update(dt)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        return_time = clock.tick(60)
        dt = return_time/1000
        screen.fill(color="Black")
        for members in drawable:
            members.draw(screen)
        for asteroid in asteroids:
            if asteroid.collides_with(new_player)==True:
                log_event("player_hit")
                print("Game Over!")
                sys.exit()
            
            for shot in shots:
                if shot.collides_with(asteroid) == True:
                    log_event("asteroid_shot")
                    shot.kill()
                    asteroid.split()

        pygame.display.flip()
        
    
    


if __name__ == "__main__":
    main()


