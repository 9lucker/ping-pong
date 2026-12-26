import pygame
from random import randint

pygame.init()

back = (200, 255, 255)
mw = pygame.display.set_mode((700, 500))
mw.fill(back)
RED = (255, 0, 0)
GREEN = (0, 255, 51)
BlUE = (0, 0, 255)
ORANGE = (255, 123, 0)
WHITE = (255, 255, 255)
YELLOW = (255, 255, 0)
LIGHT_GREEN = (200, 255, 200)
LIGHT_RED = (250, 128, 114)
BLACK = (0, 0, 0)
DARK_BLUE = (0, 0, 100)
LIGHT_BLUE = (80, 80, 255)
PURPLE = (128, 0, 128)
clock = pygame.time.Clock()
speed_x = 3
speed_y = 3
total_lose_1 = 0
total_lose_2 = 0

class Area():
    def __init__(self,  x, y, width, height, color=None):
        self.rect = pygame.Rect(x, y, width, height)
        self.fill_color = color
    
    def color(self, new_color):
        self.fill_color = new_color
    
    def fill(self):
        pygame.draw.rect(mw, self.fill_color, self.rect)
    
    def outline(self, frame_color, thickness):
        pygame.draw.rect(mw, frame_color, self.rect, thickness)

    def collidepoint(self, x, y):
        return self.rect.collidepoint(x, y)
    
    def colliderect(self, rect):
        return self.rect.colliderect(rect)

class Picture(Area):
    def __init__(self, filename, x=0, y=0, width=10, height=10):
        super().__init__(x=x, y=y, width=width, height=height, color=None)
        self.image = pygame.transform.rotate(pygame.image.load(filename), 90)

    def draw(self):
        mw.blit(self.image, (self.rect.x, self.rect.y))

class Label(Area):
    def set_text(self, text, fsize=12, text_color=BLACK):
        self.image = pygame.font.SysFont('verdana', fsize).render(text, True, text_color)

    def draw(self):
        mw.blit(self.image, (self.rect.x, self.rect.y))

class Ball(Picture):
    def collide_circle(self, rect):
        point = pygame.Vector2(self.rect.center)
        x = max(rect.left, min(rect.right, point.x))
        y = max(rect.top, min(rect.bottom, point.y))
        return point.distance_to((x, y)) <= self.rect.width/2

platform_x = 200
platform_y = 400

ball = Ball('2.png', 350, 250, 50, 50)
platform = Picture('3.png', 100, 250, 30, 100)
platform2 = Picture('3.png', 600, 250, 30, 100)

start_x = 5
start_y = 5
count = 9
for j in range(3):
    x = start_x + (27 * j)
    y = start_y + (55 * j)


move_right = False
move_left = False
move_right2 = False
move_left2 = False

game_over = False

Win = Label(350, 5, 70, 25, RED)
Win.set_text('Победа!', 50)

while not game_over:
    mw.fill(back)
    ball.draw()
    platform.draw()
    platform2.draw()
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            game_over = True

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_DOWN:
                move_right = True
            if event.key == pygame.K_UP:
                move_left = True
            if event.key == pygame.K_s:
                move_right2 = True
            if event.key == pygame.K_w:
                move_left2 = True

        elif event.type == pygame.KEYUP:
            if event.key == pygame.K_DOWN:
                move_right = False
            if event.key == pygame.K_UP:
                move_left = False
            if event.key == pygame.K_s:
                move_right2 = False
            if event.key == pygame.K_w:
                move_left2 = False

    if move_right and platform.rect.y < 400:
        platform.rect.y += 3
    if move_left and platform.rect.y > 0:
        platform.rect.y -= 3

    if move_right2 and platform2.rect.y < 400:
        platform2.rect.y += 3
    if move_left2 and platform2.rect.y > 0:
        platform2.rect.y -= 3

    ball.rect.x += speed_x
    ball.rect.y += speed_y
    
    if ball.collide_circle(platform.rect):
        speed_x = 3
    if ball.collide_circle(platform2.rect):
        speed_x = -3
    
    if ball.rect.y < 0 or ball.rect.y > 450:
        speed_y *= -1


    if ball.rect.x < (platform.rect.x - 200):
        total_lose_1 += 1

    if ball.rect.x > (platform2.rect.x + 200):
        total_lose_2 += 1

    win1 = Label(50, 5, 70, 25, BLACK)
    win1.set_text(str(total_lose_2), 50)
    win1.draw()

    win2 = Label(600, 5, 70, 25, BLACK)
    win2.set_text(str(total_lose_1), 50)
    win2.draw()

    
    if ball.rect.x < (platform.rect.x - 200) or ball.rect.x > (platform2.rect.x + 200):
        speed_random_x = randint(1, 2)
        speed_random_y = randint(1, 2)
        if speed_random_x == 1:
            speed_x *= -1
        if speed_random_y == 1:
            speed_y *= -1
        ball.rect.x = 350
        ball.rect.y = 250


        
    pygame.display.update()
    clock.tick(40)