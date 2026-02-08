import pygame
import sys
import player
import asteroid
import asteroidfield
import shot
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state, log_event

def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    #group defs###
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    #group container defs
    player.Player.containers = (updatable, drawable)
    asteroid.Asteroid.containers = (asteroids, updatable, drawable)
    asteroidfield.AsteroidField.containers = (updatable)
    shot.Shot.containers = (shots, updatable, drawable)



    p1_player = player.Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    afield = asteroidfield.AsteroidField()
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    print(f"Player Collision Flag: {p1_player.getCollisionToggle()}")



    myclock = pygame.time.Clock()
    dt = 0
    #myclock.tick(60)

#Game Loop Start
    while True:
        log_state()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return 




        screen.fill("black")
        updatable.update(dt)
        for rock in asteroids:
            if rock.collides_with(p1_player) == True and p1_player.getCollisionToggle() == 1:
                log_event("player_hit")
                print("Game over!")
                sys.exit()
            for bullet in shots:
                if bullet.collides_with(rock) == True:
                    log_event("asteroid_shot")
                    bullet.kill()
                    rock.split()



        for each in drawable:
            each.draw(screen)

        pygame.display.flip() #draw display
        myclock.tick(60) #delay loop 1/60th second, must be at end of loop
        dt = myclock.tick(60)/1000

#Game Loop End
if __name__ == "__main__":
    main()
