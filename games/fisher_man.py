import pygame, sys, random
pygame.init()

width, height = 800,600
screen = pygame.display.set_mode((width,height))
pygame.display.set_caption("Fisher Man")

clock = pygame.time.Clock()

hook_img = pygame.image.load("hook.png")
sea_img = pygame.image.load("sea.png")
boat_img = pygame.image.load("boat.png")
fish_imgs = [
    pygame.image.load("fish1.png"),
    pygame.image.load("fish2.png"),
    pygame.image.load("fish3.png"),
    pygame.image.load("fish4.png"),
    pygame.image.load("fish5.png")]
bones_img = pygame.image.load("fishbone.png")

hook_img = pygame.transform.scale(hook_img,(20,20))
sea_img = pygame.transform.scale(sea_img,(width, height))
boat_img = pygame.transform.scale(boat_img,(180,120))
fish_imgs = [pygame.transform.scale(img,(60,40)) for img in fish_imgs]
bones_img = pygame.transform.scale(bones_img,(60,40))


boat_x = 300
boat_y = 230

line_cast = False
line_y = boat_y+20

font = pygame.font.SysFont(None, 36)
fishes = []

def spawn_fish():
    is_bones = random.random()<0.2
    return{
        "x": random.randint(0,width-60),
        "y": random.randint(350,550),
        "img": bones_img if is_bones else random.choice(fish_imgs),
        "speed": random.choice([2,-2]),
        "is_bones": is_bones
    }

for _ in range(5):
    fishes.append(spawn_fish())

game = True
score = 0

def draw_line(x_start, y_start, x_end, y_end):
    mid_x = (x_start+x_end)//2
    mid_y = y_start+(y_end-y_start)//2-40
    pygame.draw.lines(screen,(50,50,50), False, [(x_start, y_start),(mid_x, mid_y), (x_end, y_end)], 2)

while game:
    screen.fill((255,255,255))
    screen.blit(sea_img,(0,0))
    screen.blit(boat_img,(boat_x,boat_y))

    if line_cast:
        draw_line(boat_x+150, boat_y+22, boat_x+90, line_y)
        screen.blit(hook_img,(boat_x+76, line_y))
        line_y+=5
        if line_y>height:
            line_cast=False
            line_y = boat_y+30
    
    for fish in fishes:
        fish["x"] += fish["speed"]
        if fish["x"]<0 or fish["x"]>width-60:
            fish["speed"]*=-1
        img_to_draw = fish["img"]
        if fish["speed"]<0:
            img_to_draw = pygame.transform.flip(fish["img"], True, False)
        
        screen.blit(img_to_draw,(fish["x"], fish["y"]))

        if line_cast and abs(fish["x"]-(boat_x+90)) <30 and line_y >= fish["y"]:
            if fish["is_bones"]:
                score -= 1
            else:
                score += 1
            fishes.remove(fish)
            fishes.append(spawn_fish())
            line_cast = False
            line_y = boat_y + 50
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            game=False
        
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and not line_cast:
                line_cast = True
                line_y = boat_y+30

    keys = pygame.key.get_pressed()
    if keys[pygame.K_a]:
        boat_x-=5
    if keys[pygame.K_d]:
        boat_x+=5

    score_text = font.render(f"Puan: {score}",True,(0,0,0))
    screen.blit(score_text,(10,10))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()