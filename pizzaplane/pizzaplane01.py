from gamegrid import *
import os
WIDTH, HEIGHT = 720, 480

win = makeGameGrid(WIDTH, HEIGHT, 1, Color.GRAY, True)
win.setTitle("Pizza Plane")
win.setSimulationPeriod(20)

DATAPATH = os.path.join(os.getcwd(), "assets")
BGWIDTH = 1067   # Breite des Hintergrundbildes
BGWIDTH2 = 533   # BGWIDTH//2 (aufgerundet)

class Background(Actor):
    
    def __init__(self):
        Actor.__init__(self, True, os.path.join(DATAPATH, "desert.png"))
        self.speed = -1
        
    def act(self):
        self.move(self.speed)
        if self.getX() < -BGWIDTH2:
            self.setX(BGWIDTH + BGWIDTH2)
            
class Plane(Actor):
    
    def __init__(self):
        Actor.__init__(self, True, os.path.join(DATAPATH, "planes.png"), 2)
        self.timer = 5
        self.updown = 2
        
    def act(self):
        if isKeyPressed(38):   # Up
            if self.getY() > 20:
                self.setY(self.getY() - self.updown)
        if isKeyPressed(40):   # Down
            if self.getY() < HEIGHT - 20:
                self.setY(self.getY() + self.updown)
                
        if self.timer == 0:
            self.showNextSprite()
            self.timer = 5
        self.timer -= 1
                
bg1 = Background()
bg2 = Background()
win.addActor(bg1, Location(BGWIDTH2, 260))
win.addActor(bg2, Location(BGWIDTH + BGWIDTH2, 260))

plane = Plane()
win.addActor(plane, Location(50, 200))

win.show()
win.doRun()