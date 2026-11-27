import pygame, random

s_w = 800
s_h = 600

# Renkler
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
BLUE = (0, 0, 255)
GREEN = (0, 255, 0)

balloon_img=[
    pygame.image.load("balloon1.png"),
    pygame.image.load("balloon2.png"),
    pygame.image.load("balloon3.png"),
    pygame.image.load("balloon4.png")]
bullet_img = pygame.image.load("bullet.png")
tank_img = pygame.image.load("tank.png")

pygame.init()

screen = pygame.display.set_mode((s_w,s_h))
pygame.display.set_caption("Balloon Shooting")

clock = pygame.time.Clock()

class Player:
    def __init__(self, x, y, width, height, speed):
        self.rect = pygame.Rect(x,y,width,height)
        self.speed = speed
        self.image = pygame.transform.scale(tank_img,(width,height))

    def move(self, keys):
        if keys [pygame.K_a] and self.rect.left > 0:
            self.rect.x -= self.speed
        if keys [pygame.K_d] and self.rect.right < s_w:
            self.rect.x += self.speed

    def draw(self, surface):
        surface.blit(self.image,self.rect)

class Bullet:
    def __init__(self, x, y, width, height, speed):
        self.rect = pygame.Rect(x,y,width,height)
        self.speed = speed
        self.image = pygame.transform.scale(bullet_img,(width,height))
    def move(self):
        self.rect.y -= self.speed
    def draw(self, surface):
        surface.blit(self.image,self.rect)

class Ballon:
    def __init__(self, x, y, radius, speed):
        self.x = x
        self.y = y
        self.radius = radius
        self.speed = speed
        self.image = pygame.transform.scale(random.choice(balloon_img),(radius*2,radius*2))
        self.rect = pygame.Rect(self.x-self.radius, self.y-self.radius,self.radius*2,self.radius*2)
    def move(self):
        self.y += self.speed
        self.rect.y = self.y
    def draw(self, surface):
        surface.blit(self.image,self.rect)

def main():
    player = Player(x=s_w//2, y=s_h-80, width=60, height=60, speed=5)
    bullets = []
    balloons = []
    score = 0

    balloon_event = pygame.USEREVENT+1
    pygame.time.set_timer(balloon_event,1000)
    game = True
    while game:
        screen.fill(WHITE)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                game = False
            if event.type == balloon_event:
                new_ballon = Ballon(
                x = random.randint(20,s_w-20),
                y = -20 ,
                radius= random.randint(20,40),
                speed=random.randint(2,5)
                )
                balloons.append(new_ballon)
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    bullet = Bullet(
                        x = player.rect.centerx-5,
                        y = player.rect.top, 
                        width = 30,
                        height = 40,
                        speed = 7
                    )
                    bullets.append(bullet)
        keys = pygame.key.get_pressed()
        player.move(keys)
        
        for bullet in bullets[:]:
            bullet.move()
            if bullet.rect.bottom<0:
                bullets.remove(bullet)
        
        for balloon in balloons[:]:
            balloon.move()
            if balloon.rect.top>s_h:
                balloons.remove(balloon)

        for bullet in bullets[:]:
            for balloon in balloons[:]:
                if bullet.rect.colliderect(balloon.rect):
                    balloons.remove(balloon)
                    bullets.remove(bullet)
                    score += 1
                    break
        player.draw(screen)
        for bullet in bullets:
            bullet.draw(screen)
        for balloon in balloons:
            balloon.draw(screen)
        

        font = pygame.font.Font(None,36)
        score_text = font.render(f"Skor: {score}",True,BLACK)
        screen.blit(score_text,(10,10))
        
        pygame.display.flip()
        clock.tick(60)

    pygame.quit()

main()