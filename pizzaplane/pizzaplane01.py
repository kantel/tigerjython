# Pizza Plane Stage
# Background Image: »PWL« (https://opengameart.org/content/seamless-desert-background-in-parts) CC0
# Aeroplane: »pzUH« (https://opengameart.org/content/free-plane-sprite) CC0
# Pizza: Twitter Twemoji (https://github.com/twitter/twemoji) MIT Lizenz
# Missile and Explosion: TigerJython Sprite-Bibliothek 
# (https://www.programmierkonzepte.ch/index.php?inhalt_links=navigation.inc.php&inhalt_mitte=sprites.html)

from gamegrid import *
from random import randint
import os
WIDTH, HEIGHT = 720, 480

DATAPATH = os.path.join(os.getcwd(), "assets")
BGWIDTH = 1067     # Breite des Hintergrundbildes
BGWIDTH2 = 533     # BGWIDTH//2 (aufgerundet)
NUM_ENEMIES = 10   # Anzahl der Feinde

class Background(Actor):
    
    def __init__(self):
        Actor.__init__(self, True, os.path.join(DATAPATH, "desert.png"))
        self.speed = -1
        
    def act(self):
        self.move(self.speed)
        if self.getX() < -BGWIDTH2:
            self.setX(BGWIDTH + BGWIDTH2)
            
class Enemy(Actor):
    
    def __init__(self):
        Actor.__init__(self, True, os.path.join(DATAPATH, "pizza.png"))
        self.speed = randint(3, 6)
        
    def reset(self):
        self.setLocation(Location(WIDTH + randint(30, 100), randint(30, HEIGHT - 30)))
        self.speed = randint(3, 6)
        
    def act(self):
        self.move(-self.speed)
        if self.getX() < -30:
            self.reset()
            
class Plane(Actor):
    
    def __init__(self):
        Actor.__init__(self, True, os.path.join(DATAPATH, "planes.png"), 2)
        self.timer = 5
        self.firecount = 0
        self.updown = 2
        
    def fire(self):
        if self.firecount < 0:   # Flieger ist wieder feuerbereit
            missile = Missile()
            enemyList = win.getActors(Enemy)
            for enemy in enemyList:
                missile.addCollisionActor(enemy)
            win.addActor(missile, Location(self.getX() + 15, self.getY()))
            self.firecount = 15
        
    def act(self):
        if isKeyPressed(38):   # Up
            if self.getY() > 20:
                self.setY(self.getY() - self.updown)
        if isKeyPressed(40):   # Down
            if self.getY() < HEIGHT - 20:
                self.setY(self.getY() + self.updown)
        if isKeyPressed(32):   # Space
            self.fire()
                
        if self.timer == 0:    # Drehbewegung des Propellors
            self.showNextSprite()
            self.timer = 5
            
        self.timer -= 1
        self.firecount -= 1
        
class Missile(Actor):
    
    def __init__(self):
        Actor.__init__(self, True, os.path.join(DATAPATH, "missile.png"))
        self.speed = 5
        
    def act(self):
        self.move(self.speed)
        if self.getX() >= WIDTH + 20:
            win.removeActor(self)
            
    def collide(self, actor1, actor2):
        xpos = actor2.getX()
        ypos = actor2.getY()
        win.removeActor(self)
        actor2.reset()
        hit = Explosion()
        win.addActor(hit, Location(xpos, ypos))
        # win.doPause()   # für Screenshot
        return 0
    
class Explosion(Actor):
    
    def __init__(self):
        Actor.__init__(self, True, os.path.join(DATAPATH, "explosion.png"))
        self.timer = 5
        
    def act(self):
        self.timer -= 1
        if self.timer <= 0:
            win.removeActor(self)

win = makeGameGrid(WIDTH, HEIGHT, 1, Color.GRAY, True)
win.setTitle("Pizza Plane – The Attack of the Killer Pizzas")
win.setSimulationPeriod(20)
                                                             
bg1 = Background()
bg2 = Background()
win.addActor(bg1, Location(BGWIDTH2, 260))
win.addActor(bg2, Location(BGWIDTH + BGWIDTH2, 260))

for _ in range(NUM_ENEMIES):
    pizza = Enemy()
    win.addActor(pizza, Location(WIDTH + randint(30, 100), randint(30, HEIGHT - 30)))

plane = Plane()
win.addActor(plane, Location(50, 200))

win.show()
win.doRun()