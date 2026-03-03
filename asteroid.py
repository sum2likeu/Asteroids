import circleshape,pygame,constants,logger,random
from circleshape import CircleShape
from constants import LINE_WIDTH,ASTEROID_MIN_RADIUS
from logger import log_event
class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
    def draw(self, screen):   
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)
    def update(self, dt):
        self.position += (self.velocity * dt)
    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            angle = random.uniform(20,50)
            vectorone = self.velocity.rotate(angle)
            vectortwo = self.velocity.rotate(-angle)
            newradius = self.radius - ASTEROID_MIN_RADIUS
            ast1 = Asteroid(self.position.x,self.position.y, newradius)
            ast2 = Asteroid(self.position.x,self.position.y, newradius)
            ast1.velocity = vectorone * 1.2
            ast2.velocity = vectortwo * 1.2
        