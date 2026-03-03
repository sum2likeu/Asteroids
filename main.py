import pygame,constants,logger,player,asteroidfield,sys,shot
from logger import log_state,log_event
from constants import SCREEN_HEIGHT,SCREEN_WIDTH
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot
def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    pygame.init()
    shots = pygame.sprite.Group()
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    Shot.containers =(drawable,updatable,shots)
    AsteroidField.containers = (updatable)
    Asteroid.containers = (asteroids, updatable, drawable)
    Player.containers = (updatable, drawable)
    asteroid_field = AsteroidField()
    
    clock = pygame.time.Clock()
    dt = 0
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    Player1 = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)

    while True:
        dt = clock.tick(60) / 1000

        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        
        for thing1 in updatable:
            thing1.update(dt)
        for a in asteroids:
                occur = Player1.collides_with(a)
               
                if occur == True:
                    log_event("player_hit")
                    print("Game over!")
                    sys.exit()
                for s in shots:
                    hitoccur = s.collides_with(a)
                    if hitoccur == True:
                        log_event("asteroid_shot")
                        a.split()
                        s.kill()

        for thing2 in drawable:
            thing2.draw(screen)
        for thing3 in asteroids:
            thing3.draw(screen)
            thing3.update(dt)
        
        pygame.display.flip()
         
        

if __name__ == "__main__":
    main()
