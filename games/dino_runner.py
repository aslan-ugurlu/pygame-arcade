import pygame, random

pygame.init()

width, height = 800, 400
ground_h = height-50
gravity = 1
jump_s = -17
speed = 5

white = (255,255,255)
black = (0,0,0)

dino_img = pygame.image.load("dinosaur.png")
cac_img = pygame.image.load("cactus.png")

dino_w, dino_h = 50,50
cac_w, cac_h = 30,50
dino_img = pygame.transform.scale(dino_img,(dino_w,dino_h))
cac_img = pygame.transform.scale(cac_img,(cac_w,cac_h))

screen = pygame.display.set_mode((width,height))
pygame.display.set_caption("Dino Runner")

font = pygame.font.Font(None,36)

class Dinosaur:
    def __init__(self):
        self.x = 50
        self.y = ground_h-dino_h
        self.vel_y = 0
        self.is_jump = False
    
    def jump(self):
        if not self.is_jump:
            self.vel_y = jump_s
            self.is_jump = True

    def update(self):
        self.vel_y += gravity
        self.y += self.vel_y
        if self.y >= ground_h - dino_h:
            self.y = ground_h-dino_h
            self.is_jump = False

    def draw(self):
        screen.blit(dino_img,(self.x,self.y))

class Cactus:
    def __init__(self):
        self.x = width
        self.y = ground_h - cac_h
        self.speed = speed

    def update(self):
        self.x -=self.speed

    def draw(self):
        screen.blit(cac_img,(self.x,self.y))

    def off_screen(self):
        return self.x < -cac_w
    
    def collision(self, dino):
        dino_rect = pygame.Rect(dino.x, dino.y, dino_w, dino_h)
        cac_rect =pygame.Rect(self.x, self.y, cac_w, cac_h)
        return dino_rect.colliderect(cac_rect)
    

game = True
clock = pygame.time.Clock()
dino = Dinosaur()
cacti = []
score = 0
game_over = False

while game:
    screen.fill(white)
    pygame.draw.line(screen, black,(0,ground_h), (width, ground_h),3)

    if not game_over:
        dino.update()
        dino.draw()

        if len(cacti) == 0 or (cacti[-1].x<width-random.randint(200,400)):
            cacti.append(Cactus())

        for cactus in cacti:
            cactus.update()
            cactus.draw()
            if cactus.off_screen():
                cacti.remove(cactus)
            
            if cactus.collision(dino):
                game_over = True
    
        score += 1

        score_text = font.render(f"Score: {score}", True, black)
        screen.blit(score_text,(10,10))
    
    else:
        game_over_text = font.render("Game Over", True, black)
        screen.blit(game_over_text,(width//2-150, height//2))
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            game = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and not game_over:
                dino.jump()

            if event.key == pygame.K_r and game_over:
                dino = Dinosaur()
                cacti = []
                score = 0
                game_over = False
    pygame.display.flip()
    clock.tick(60)

pygame.quit()

