import pygame
from pygame.locals import *
pygame.init()
screen=pygame.display.set_mode((800,600))
objectx=200
objecty=200
rocket=pygame.image.load("rocketinspace/rocket.png")
spacebg=pygame.image.load("rocketinspace/space.png")
keys=[False,False,False,False]







while True:
    for i in pygame.event.get():
        if i.type == pygame.QUIT:
            exit()
        if i.type==pygame.KEYDOWN:
            if i.key==K_UP:
                objecty=objecty-2
            elif i.key==K_DOWN:
                objecty=objecty+2
    screen.blit(spacebg,(0,0))
    screen.blit(rocket,(objectx,objecty))
    pygame.display.update()
        
