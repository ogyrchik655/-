import pygame
pygame.init()
clock = pygame.time.Clock()

floor = "floor.png"
ball = "ball.png"

win_height = 500
win_width = 700
window = pygame.display.set_mode((win_height, win_width))
BLACK = (0, 0, 0)

window.fill(BLACK)

class Parent():
  
    def __init__(self, player_image, player_x, player_y, size_x, size_y, player_speed):
        
        self.image = pygame.transform.scale(pygame.image.load(player_image), (size_x, size_y))
        self.speed = player_speed

        
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y
 

    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))


class Player1(Parent):
    def update(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] and self.rect.x > 5:
            self.rect.x -= self.speed
        if keys[pygame.K_RIGHT] and self.rect.x < win_width - 80:
            self.rect.x += self.speed
        
class Player2(Parent):
    def update(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_A] and self.rect.x > 5:
            self.rect.x -= self.speed
        if keys[pygame.K_D] and self.rect.x < win_width - 80:
            self.rect.x += self.speed

# class Ball22(Parent):
#      def update(self):
#        self.rect.y += self.speed
    
#        if self.rect.y > win_height:
           
           

        
floor1 = Player1(floor, 5, win_height - 100, 80, 100, 10)
floor2 = Player1(floor, 5, win_height - 300, 80, 100, 10)
ball1 = Ball22(ball, 10, win_height - 200, 80, 100, 10)


game = True
finish = False

while game:

    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            game = False
        
    if not finish:
        floor1.update()
        floor1.reset()

        floor2.update()
        floor2.reset()







    pygame.display.update()
    clock.tick(60)
