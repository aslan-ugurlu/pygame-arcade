import pygame, sys, random

pygame.init()
width, height = 600, 640
screen = pygame.display.set_mode((width,height))
pygame.display.set_caption("Ice Tower")

white = (255,255,255)
black = (0,0,0)

clock = pygame.time.Clock()
FPS = 60

wall_minspeed , wall_maxspeed= 3, 5
wall_height =  20

class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.ice_img = pygame.image.load("ice.png").convert_alpha()
        self.image = pygame.transform.scale(self.ice_img,(40,60))
        self.rect = self.image.get_rect()
        self.rect.center=(width//2, height//2)
        self.speed_x = 0
        self.speed_y = 0
        self.in_vul = False
        self.invul_timer = 0

    def update(self, dt):
        if self.in_vul:
            self.invul_timer -= dt
            if self.invul_timer <=0:
                self.in_vul = False
        keys = pygame.key.get_pressed()
        self.speed_x = 0
        if keys[pygame.K_LEFT]:
            self.speed_x = -5
        if keys[pygame.K_RIGHT]:
            self.speed_x = 5
        self.rect.x += self.speed_x

        if self.rect.left<0:
            self.rect.left = 0
        if self.rect.right>width:
            self.rect.right = width

        self.speed_y = min(self.speed_y + 0.5, 10)
        self.rect.y += self.speed_y

        if self.rect.bottom > height:
            self.rect.bottom = height
            self.speed_y=0

class WallPart(pygame.sprite.Sprite):
    def __init__(self,x,y,width, height, speed):
        super().__init__()
        self.image = pygame.Surface((width, height))
        self.image.fill(black)
        self.rect = self.image.get_rect(topleft = (x,y))
        self.speed = speed

    def update(self):
        self.rect.y += self.speed
        if self.rect.top > height:
            self.kill()
            global score
            score+=1

class Heart(pygame.sprite.Sprite):
    def __init__(self, x,y):
        super().__init__()
        self.image = pygame.image.load("heart.png").convert_alpha()
        self.image = pygame.transform.scale(self.image,(30,30))
        self.rect = self.image.get_rect(center=(x,y))
        self.speed = random.randint(2,5)
    def update(self):
        self.rect.y += self.speed
        if self.rect.top > height:
            self.kill()

all_sprites = pygame.sprite.Group()
walls = pygame.sprite.Group()
hearts = pygame.sprite.Group()
player = Player()
all_sprites.add(player)
lives = 5
score = 0
font = pygame.font.SysFont(None,36)

wall_event = pygame.USEREVENT+1
pygame.time.set_timer(wall_event,2000)

heart_event = pygame.USEREVENT+2
pygame.time.set_timer(heart_event,5000)


game = False

while not game:
    dt = clock.tick(FPS) / 1000.0
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            game = True
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                if player.rect.bottom >= height or player.speed_y == 0:
                    player.speed_y = -10

        if event.type == wall_event:
            gap_width = random.randint(80,120)
            gap_x = random.randint(50,width- gap_width-50)
            wall_y = - wall_height
            wall_speed = random.randint(wall_minspeed, wall_maxspeed)

            if gap_x > 0:
                left_wall = WallPart(0,wall_y,gap_x,wall_height,wall_speed)
                walls.add(left_wall)
                all_sprites.add(left_wall)

            right_wallw = width-(gap_x+ gap_width)
            if right_wallw>0:
                right_wall = WallPart(gap_x+gap_width,wall_y,right_wallw,wall_height, wall_speed)
                walls.add(right_wall)
                all_sprites.add(right_wall)
        if event.type == heart_event:
            heart_x = random.randint(50, width-50)
            heart_y = -30
            heart = Heart(heart_x, heart_y)
            hearts.add(heart)
            all_sprites.add(heart)

    player.update(dt)
    walls.update()
    hearts.update()

    collided_walls = pygame.sprite.spritecollide(player, walls, False)
    if collided_walls and not player.in_vul:
        landed = False
        for wall in collided_walls:
            prev_bottom = player.rect.bottom - player.speed_y
            if player.speed_y > 0 and prev_bottom <= wall.rect.top + 5:
                player.rect.bottom = wall.rect.top
                player.speed_y = 0
                landed = True
                break
        if not landed:
            player.rect.center = (width//2, height//2)
            player.speed_y = 0
            player.in_vul = True
            player.invul_timer = 1.0
            lives-=1
            if lives <= 0:
                game = True
            for w in walls:
                w.kill()
    heart_coll = pygame.sprite.spritecollide(player,hearts, True)
    for _ in heart_coll:
        lives += 1

    screen.fill(white)
    all_sprites.draw(screen)
    
    lives_text = font.render(f"Can: {lives}", True, black)
    score_text = font.render(f"Score: {score}", True, black)
    screen.blit(lives_text,(10,10))
    screen.blit(score_text,(10,40))

    pygame.display.flip()

pygame.quit()
sys.exit()