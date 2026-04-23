import pygame

WHITE = (255,255,255)
BLACK = (0,0,0)
GREEN = (0,255,0)
RED = (255,0,0)
CYAN = (0,255,255)
YELLOW = (255,255,0)
PURPLE = (128,0,128)

class Spot:

    def __init__(self,row,col,width):
        self.row=row
        self.col=col
        self.x=col*width
        self.y=row*width
        self.width=width
        self.color=WHITE

    def is_obstacle(self):
        return self.color==BLACK

    def make_start(self):
        self.color=GREEN

    def make_goal(self):
        self.color=RED

    def make_obstacle(self):
        self.color=BLACK

    def make_open(self):
        self.color=CYAN

    def make_closed(self):
        self.color=YELLOW

    def make_path(self):
        self.color=PURPLE

    def reset(self):
        self.color=WHITE

    def draw(self,win):
        pygame.draw.rect(win,self.color,(self.x,self.y,self.width,self.width))