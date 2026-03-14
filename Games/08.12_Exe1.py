import pygame, sys, random, time

pygame.init()

fps = 60
FramePerSec = pygame.time.Clock()

#Renkler
blue=(0,0,255)
red=(255,0,0)
green=(0,255,0)
black=(0,0,0)
white=(255,255,255)

#Font ayarı
font=pygame.font.SysFont("Verdana",60)
font_small = pygame.font.SysFont("Verdana",20)
game_over = font.render("Game Over",True,black)

s_w=400
s_h=600
speed = 5
score = 0

win = pygame.display.set_mode((s_w,s_h))
bg=pygame.image.load("yol.jpg")
pygame.display.set_caption("Escape The Accident")
win.fill(white)

class Enemy(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.image.load("Enemy.png")
        self.rect = self.image.get_rect()
        self.rect.center=(random.randint(40,s_w-40),0)
    def move(self):
        global score
        self.rect.move_ip(0,speed)
        if (self.rect.bottom>s_h):
            score += 1
            self.rect.top=0
            self.rect.center=(random.randint(40,s_w-40),0)

class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.image.load("Player.png")
        self.rect = self.image.get_rect()
        self.rect.center = (s_w/2-40,s_h-80)
    def move(self):
        pressed_keys = pygame.key.get_pressed()
        if self.rect.left > 0:
            if pressed_keys[pygame.K_LEFT] or pressed_keys[pygame.K_a]:
                self.rect.move_ip(-5,0)
        if self.rect.right < s_w:
            if pressed_keys[pygame.K_RIGHT] or pressed_keys[pygame.K_d]:
                self.rect.move_ip(5,0)
class Heart(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.image.load("543f3cd4-7d3a-4860-bcd6-c8afeaa86c56.png")
        self.rect = self.image.get_rect()
        self.rect.center =(random.randint(40,s_w-40),0)
    def move(self):
        self.rect.move_ip(0,speed)
        if self.rect.bottom > s_h:
            self.kill()

hearts = pygame.sprite.Group()
enemies = pygame.sprite.Group()
all_sprites = pygame.sprite.Group()

P1 = Player()
all_sprites.add(P1)

E1 = Enemy()
enemies.add(E1)
all_sprites.add(E1)

def spawn_enemy(): #yeni düşman oluşturma
    enemy = Enemy()
    enemies.add(enemy)
    all_sprites.add(enemy)

#Durum-Zaman ayarlaması
inc_speed = pygame.USEREVENT +1
spawn_heart = pygame.USEREVENT +2
pygame.time.set_timer(inc_speed,1000)
pygame.time.set_timer(spawn_heart,5000)

lives = 3
heart_icon = pygame.image.load("543f3cd4-7d3a-4860-bcd6-c8afeaa86c56.png")

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if event.type == inc_speed:
            speed += 0.5
        if event.type == spawn_heart:
            new_heart = Heart()
            hearts.add(new_heart)
            all_sprites.add(new_heart)


    win.blit(bg,(0,0))
    #scores = font_small.render("Score: ", str(score),True,black)
    scores = font_small.render(f"Score: {score}",True,black)
    win.blit(scores,(10,10))

    for i in  range(lives):
        win.blit(heart_icon,(10+i*30,40))

    for entity in all_sprites:
        win.blit(entity.image,entity.rect)
        entity.move()

    if pygame.sprite.spritecollideany(P1,hearts):
        lives+=1
        for heart in pygame.sprite.spritecollide(P1,hearts,True):
            heart.kill()



    if pygame.sprite.spritecollideany(P1,enemies):
        pygame.mixer.Sound("crash.wav").play()
        lives-=1
        for enemy in pygame.sprite.spritecollide(P1,enemies,True):
            enemy.kill()
        if lives>0:
            spawn_enemy()
        if lives==0:
            time.sleep(0.5)
            win.fill(red)
            win.blit(game_over,(30,250))
            pygame.display.update()
            for entity in all_sprites:
                entity.kill()
            time.sleep(2)
            pygame.quit()
            sys.exit()

        

    pygame.display.update()
    FramePerSec.tick(fps)