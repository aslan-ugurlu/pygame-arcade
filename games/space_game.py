import pygame , random

pygame.init()

width , height = 800, 600

screen = pygame.display.set_mode((width,height))
pygame.display.set_caption("SPACE Game")

white = (255,255,255)
red = (255,0,0)

player_img = pygame.image.load("spacecraft.png")
player_img = pygame.transform.scale(player_img,(60,60))

enemy_img = pygame.image.load("ufo.png")
enemy_img = pygame.transform.scale(enemy_img,(60,60))

player = pygame.Rect(width//2-25, height- 80,50,50)
p_speed = 5
p_lives = 5
score = 0

bullets = []
b_speed = 7
b_time = 15
b_wait = 0

enemies = []
enemy_bullet = []
e_speed = 2
e_bspeed = 4
enemy_spawn_time = 100

clock = pygame.time.Clock()

game = True

while(game):
    clock.tick(60)
    screen.fill((0,0,0))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            game = False
    
    keys = pygame.key.get_pressed()
    if keys[pygame.K_a] and player.x > 0:
        player.x -= p_speed
    if keys[pygame.K_d] and player.x < width-50:
        player.x += p_speed
    if keys[pygame.K_SPACE]:
        if len(bullets)<5 and b_wait == 0:
            bullets.append(pygame.Rect(player.x+22, player.y, 6, 15))
            b_wait=b_time
    if b_wait>0:
        b_wait-=1

    for bullet in bullets[:]:
        bullet.y -= b_speed
        if bullet.y<0:
            bullets.remove(bullet)
    
    if random.randint(1,enemy_spawn_time) == 1:
        enemies.append(pygame.Rect(random.randint(0, width-50), 10, 50, 50))

    for enemy in enemies [:]:
        enemy.y += e_speed
        if enemy.y>height:
            enemies.remove(enemy)
            p_lives-=1
            if p_lives<=0:
                game=False
        
        if random.randint(1, enemy_spawn_time) == 1:
            enemy_bullet.append(pygame.Rect(enemy.x+22, enemy.y +50, 6, 15))
    
    for bullet in enemy_bullet[:]:
        bullet.y += e_bspeed
        if bullet.y > height:
            enemy_bullet.remove(bullet)

    for bullet in bullets[:]:
        for enemy in enemies[:]:
            if bullet.colliderect(enemy):
                bullets.remove(bullet)
                enemies.remove(enemy)
                score += 5
                if score%50==0:
                    p_lives+=1
                break

    for bullet in enemy_bullet[:]:
        if bullet.colliderect(player):
            enemy_bullet.remove(bullet)
            p_lives-=1
            if p_lives == 0:
                game = False

    screen.blit(player_img,(player.x, player.y))
    for enemy in enemies:
        screen.blit(enemy_img,(enemy.x, enemy.y))
    
    for bullet in bullets:
        pygame.draw.rect(screen, white, bullet)
    for bullet in enemy_bullet:
        pygame.draw.rect(screen, red, bullet)
    font = pygame.font.Font(None,36)
    score_text = font.render(f"Score: {score}",True, white)
    lives_text = font.render(f"Lives: {p_lives}",True, white)
    screen.blit(score_text,(10,10))
    screen.blit(lives_text,(width-120, 10))
    pygame.display.flip()

pygame.quit()