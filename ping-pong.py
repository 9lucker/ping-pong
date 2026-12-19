import pygame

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

    

platform_x = 200
platform_y = 400

ball = Picture('2.png', 160, 200, 50, 50)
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
            if event.key == pygame.K_RIGHT:
                move_right = True
            if event.key == pygame.K_LEFT:
                move_left = True

        elif event.type == pygame.KEYUP:
            if event.key == pygame.K_RIGHT:
                move_right = False
            if event.key == pygame.K_LEFT:
                move_left = False

    if move_right:
        platform.rect.x += 3
    if move_left:
        platform.rect.x -= 3

    ball.rect.x += speed_x
    ball.rect.y += speed_y
    
    if ball.colliderect(platform.rect):
        speed_y *= -1
    
    if ball.rect.y < 1:
        speed_y *= -1
    
    if ball.rect.x > 450 or ball.rect.x < 0:
        speed_x *= -1
    
    if ball.rect.y > (platform.rect.y + 20):
        time_text = Label(150, 200, 50, 50, back)
        time_text.set_text('YOU LOSE', 65, RED)
        time_text.draw()
        game_over = True



        
    pygame.display.update()
    clock.tick(40)


















