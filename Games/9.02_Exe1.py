import pygame, random

pygame.init()

width, height = 600 , 400
t_size = 30
fps = 10

BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
BLUE = (0, 0, 255)
RED = (255, 0, 0)

pacman_img = pygame.image.load("pacman.png")
ghost_img = [pygame.image.load(f"ghost {i}.png") for i in range (1,4)]

pacman_img = pygame.transform.scale(pacman_img,(t_size,t_size))
ghost_img = [pygame.transform.scale(img,(t_size,t_size)) for img in ghost_img]

pacman_heal = 3


maze = [
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
    [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
    [1, 0, 1, 1, 1, 0, 1, 1, 1, 0, 1, 1, 1, 0, 1, 1, 1, 0, 0, 1],
    [1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 0, 1],
    [1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 1],
    [1, 0, 1, 1, 1, 0, 1, 1, 1, 0, 1, 1, 1, 0, 1, 1, 1, 0, 0, 1],
    [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
    [1, 0, 1, 0, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 0, 1],
    [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
    [1, 1, 0, 1, 1, 1, 1, 0, 1, 0, 1, 0, 1, 1, 1, 1, 0, 1, 0, 1],
    [1, 1, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 1, 1, 1, 1, 0, 0, 0, 1],
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]
]

screen = pygame.display.set_mode((width,height))
pygame.display.set_caption("Pac-Man")

font = pygame.font.SysFont(None,30)

class Pacman:
    def __init__(self,x,y):
        self.x = x 
        self.y = y
        self.speed = t_size
        self.score = 0
        self.direction = "RIGHT"

    def move(self,dx,dy,direction):
        new_x = self.x+dx
        new_y = self.y+dy
        if maze[new_y//t_size][new_x//t_size] != 1:
            self.x = new_x
            self.y = new_y
            self.direction = direction
            if maze[new_y//t_size][new_x//t_size] == 0:
                maze[new_y//t_size][new_x//t_size] = 2
                self.score+=10

    def draw(self,screen):
        rotated_img = pacman_img
        if self.direction == "LEFT":
            rotated_img = pygame.transform.rotate(pacman_img,180)
        elif self.direction == "UP":
            rotated_img = pygame.transform.rotate(pacman_img,90)
        elif self.direction == "DOWN":
            rotated_img = pygame.transform.rotate(pacman_img,-90)
        screen.blit(rotated_img,(self.x,self.y))

class Ghost:
    def __init__(self,x,y,img):
        self.x = x 
        self.y = y
        self.img = img
    
    def move(self):
        directions = [(t_size, 0), (-t_size, 0), (0, t_size), (0, -t_size)]
        random.shuffle(directions)
        for dx,dy in directions:
            new_x = self.x+dx
            new_y = self.y+dy
            if maze[new_y//t_size][new_x//t_size] != 1:
                self.x = new_x
                self.y = new_y
                break

    def draw(self, screen):
        screen.blit(self.img,(self.x,self.y))
    def check_collision(self, pacman):
        return self.x == pacman.x and self.y == pacman.y
    
pacman = Pacman(t_size,t_size)
ghosts = [Ghost(t_size*(i+3),t_size*5,ghost_img[i])for i in range(3)]

def draw_maze():
    for row_index, row in enumerate(maze):
        for col_index, cell in enumerate(row):
            if cell == 1:
                pygame.draw.rect(screen,BLUE,(col_index*t_size, row_index*t_size, t_size,t_size))
            elif cell == 0:
                pygame.draw.circle(screen,WHITE,(col_index*t_size + t_size//2, row_index * t_size+t_size // 2),3)

def text():
    score_text = font.render(f"Score: {pacman.score}", True, WHITE)
    heal_text = font.render(f"Can: {pacman_heal}", True, WHITE)
    screen.blit(score_text,(10,10))
    screen.blit(heal_text,(200,10))

def check_win():
    for row in maze:
        if 0 in row: 
            return False
    return True

game = True
clock = pygame.time.Clock()

while(game):
    screen.fill(BLACK)
    draw_maze()
    pacman.draw(screen)
    for ghost in ghosts:
        ghost.move()
        ghost.draw(screen)
        text()
        if ghost.check_collision(pacman):
            if pacman_heal == 0:
                print("Game Over")
                game=False
            elif pacman_heal > 0:
                pacman_heal-=1
    if check_win():
        screen.fill(BLACK)
        win_text = font.render("You Win!", True, BLUE)
        screen.blit(win_text,(width//2-50,height//2))
        pygame.display.flip()
        pygame.time.delay(2000)
        game = False
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            game = False
        
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_a:
                pacman.move(-t_size, 0, "LEFT")
            elif event.key == pygame.K_d:
                pacman.move(t_size, 0, "RIGHT")
            elif event.key == pygame.K_w:
                pacman.move(0, -t_size, "UP")
            elif event.key == pygame.K_s:
                pacman.move(0, t_size, "DOWN")
    pygame.display.flip()
    clock.tick(fps)

pygame.quit()