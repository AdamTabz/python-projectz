import pygame
pygame.init()
screen=pygame.display.set_mode((500,500))
class bal():

    def __init__(self,x,y,radius,color):
        self.x=x
        self.y=y
        self.radius=radius
        self.color=color
    def draw(self):
        pygame.draw.circle(screen,self.color,(self.x, self.y),self.radius)
    def update(self):
        keys=pygame.key.get_pressed()
        if keys[pygame.K_RIGHT]:
            self.x+=3
        if keys[pygame.K_LEFT]:
            self.x-=3
        if keys[pygame.K_UP]:
            self.y-=3
        if keys[pygame.K_DOWN]:
            self.y+=3
        if keys[pygame.K_SPACE] and self.color=="red":
            self.color="blue"
        elif keys[pygame.K_SPACE]:
            self.color="red"
bal1=bal(100,100,5,"red")
while True:
    screen.fill("white")
    bal1.draw()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
    bal1.update()
    pygame.display.update()

    