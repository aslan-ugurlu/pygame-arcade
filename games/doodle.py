import pygame, random, sys
width, height = 400, 600

WHITE = (255, 255, 255)
GREEN = (0, 255, 0)
BLACK = (0, 0, 0)

pygame.init()
screen = pygame.display.set_mode((width,height))
clock = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 24)

bg_img = pygame.image.load("doodle_bg.jpeg")
bg_img = pygame.transform.scale(bg_img, (width, height))

doodle_img = pygame.image.load("doodle.png")
doodle_img = pygame.transform.scale(doodle_img, (50,50))

hat_img = pygame.image.load("propeller_hat.png")
hat_img = pygame.transform.scale(hat_img, (35,35))

player_rect = doodle_img.get_rect()
player_rect.center = (width//2, height-100)

platforms = [(width//2-50, height-50, 100, 10)]
for i in range(8):
    attemp = 0
    while attemp < 10:
        new_platform = (random.randint(0,width-80), height-(i*80), 100, 10)
        if all(abs(new_platform[1]-p[1]) > 55 for p in platforms):
            platforms.append(new_platform)
            break
        attemp += 1
vel_y = 0
gravity = 0.4
jump_s = -10
score = 0

hat_rect = None
hat_s = False

game = True

while(game):
    screen.blit(bg_img,(0,0))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            game = False

    keys = pygame.key.get_pressed()
    if keys[pygame.K_a]:
        player_rect.x -= 5
    if keys[pygame.K_d]:
        player_rect.x += 5
    
    vel_y += gravity
    player_rect.y += vel_y

    for plat in platforms:
        px, py, pw, ph = plat
        if player_rect.colliderect(pygame.Rect(px,py,pw,ph)) and vel_y > 0:
            if player_rect.bottom >= py and player_rect.bottom <= py + 10:
                vel_y = jump_s
                player_rect.bottom = py

    if player_rect.y < height//2:
        player_rect.y = height//2
        score += int(abs(vel_y))
        for i in range(len(platforms)):
            platforms[i] = (platforms[i][0],platforms[i][1] + abs(vel_y), platforms[i][2], platforms[i][3])
    
    if platforms[0][1] > height:
        platforms.pop(0)
        new_platform = (random.randint(0,width-100),0,100,10)
        platforms.append(new_platform)

    if player_rect.x < 0:
        player_rect.x = 0
    if player_rect.x > width - player_rect.width:
        player_rect.x = width-player_rect.width
    if player_rect.y > height:
        print("Oyun Bitti Skor: ", score)
        game=False
    if score > 1000 and not hat_s and hat_img:
        chosen_p = random.choice(platforms)
        hat_rect = pygame.Rect(chosen_p[0]+30, chosen_p[1]-40,40,40)
        hat_s = True

    if hat_s and hat_rect and chosen_p:
        hat_rect.y = chosen_p[1]-40
        screen.blit(hat_img, hat_rect)
    
    if hat_s and hat_rect and hat_rect.y > height:
        hat_s = False
        hat_rect = None


    if hat_s and hat_rect and player_rect.colliderect(hat_rect):
        score += 200
        hat_s = False
        hat_rect = None

    for plat in platforms:
        pygame.draw.rect(screen, GREEN, plat)

    screen.blit(doodle_img, player_rect)

    score_t = font.render(f"Score: {score}", True, BLACK)
    screen.blit(score_t,(10,10))

    pygame.display.update()
    clock.tick(60)
pygame.quit()