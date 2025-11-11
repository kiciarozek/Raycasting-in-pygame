import pygame
import math
import random

#wartości ekranu itp
WIDTH, HEIGHT = 200,200
HALF_WIDTH = WIDTH / 2

screen = pygame.Surface((WIDTH,HEIGHT))
display = pygame.display.set_mode((WIDTH * 7,HEIGHT * 7),0,16)

clock = pygame.time.Clock()

pygame.display.set_caption('Okno')

# stałe zmienne, mniej używania zasobów kompa itp
FOV = 60
HALF_FOV = FOV / 2
NUM_RAYS  = WIDTH // 2
HALF_NUM_RAYS = NUM_RAYS // 2
DELTA_ANGLE = FOV / NUM_RAYS 
MAX_DEPTH = 20
PI = math.pi
DEGTORAD = PI / 180

class Player:
    def __init__(self,x,y):
        # ustawianie jakiś zmiennych
        self.x = x
        self.y = y
        self.speed = 5
        self.image = pygame.Surface((25,25))
        self.image.fill('yellow')
        self.rect = self.image.get_rect(topleft = (self.x,self.y))

        self.angle = 90
        self.delta_x = 0
        self.delta_y = 0

        self.x_map = self.x // 50
        self.y_map = self.y // 50

    def draw(self):
        self.rect = self.image.get_rect(topleft = (self.x,self.y))
        display.blit(self.image,self.rect)

        pygame.draw.line(screen,"yellow", (self.rect.centerx, self.rect.centery), (self.rect.centerx + self.delta_x * 10, self.rect.centery + self.delta_y * 10) , 5)

    def move(self):
        keys = pygame.key.get_pressed()

        if keys[pygame.K_d]:
            self.angle += 2

        if keys[pygame.K_a]:
            self.angle -= 2
        
        if self.angle < 0:
            self.angle += 360
        elif self.angle > 360:
            self.angle -= 360

        # używanie trygonometri do poruszania się pod kątem
        self.delta_x = math.cos(self.angle * DEGTORAD ) * 2
        self.delta_y = math.sin(self.angle * DEGTORAD) * 2

        if keys[pygame.K_w]:
            self.x += self.delta_x
            self.y += self.delta_y

        if keys[pygame.K_s]:
            self.x -= self.delta_x
            self.y -= self.delta_y
        
        self.x_map = self.x // 50
        self.y_map = self.y // 50
        

gracz = Player(215,215)

mapa = [
    [1,1,1,1,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
    [1,0,0,0,0,0,0,0,0,1,1,0,0,0,0,0,0,0,0,1],
    [1,0,0,0,0,0,0,0,0,1,1,0,0,0,0,0,1,1,1,1],
    [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,1],
    [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1],
    [0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,1],
    [1,0,0,0,0,0,0,1,0,1,1,0,0,0,0,1,0,0,0,1],
    [1,0,0,0,0,1,1,1,0,1,1,0,0,0,0,0,0,0,0,1],
    [1,0,0,0,0,0,0,0,0,1,1,0,0,0,0,0,0,0,0,1],
    [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1]
]

def draw_map(map):
    for yp,y in enumerate(map):
        for xp,x in enumerate(y):
            if x == 1:
                pygame.draw.rect(screen,"white",pygame.Rect(xp*50,yp*50,49,49))
            else:
                pygame.draw.rect(screen,"black",pygame.Rect(xp*50,yp*50,49,49))

def draw_rays():
    # początkowy kąt promienia 
    ray_angle = gracz.angle - HALF_FOV

    #rng = math.sin(random.randint(1,1000))
    #rngr = random.randint(0,255)
    #rngg = random.randint(0,255)
    #rngb = random.randint(0,255)

    for ray in range(WIDTH):
        # idk xDD coś chyba że odległość od ścian aaaaaaaaaaaaa
        rayCos = math.cos(ray_angle * DEGTORAD)
        raySin = math.sin(ray_angle * DEGTORAD)

        rayx = gracz.x
        rayy = gracz.y

        # szukamy bloku z którym się zderzy promień
        wall = 0
        while wall == 0:
            rayx += rayCos
            rayy += raySin
            wall = mapa[math.floor(rayy // 50)][math.floor(rayx // 50)]

        # twierdzenie pitagorasa, aby mieć odległość
        distance = math.sqrt(math.pow((gracz.x - rayx) / 50, 2) + math.pow((gracz.y - rayy) / 50, 2))
        # usuwanie efektu rybiego oka
        distance = distance * math.cos(DEGTORAD * (ray_angle - gracz.angle))
        
        # wysokość ścianyyyy (floor to jakby usuwasz wszystko po przecinku co nie)
        wall_height = math.floor(HALF_WIDTH / distance)

        # odcień, im dalej tym ciemniej (moje obliczenia na to są do dupy xD)
        shade = (30 - distance) / 30
        
        pygame.draw.line(screen, "blue", (ray, 0), (ray, HALF_WIDTH - wall_height))
        pygame.draw.line(screen, (255 * shade,0,0), (ray, HALF_WIDTH - wall_height), (ray, HALF_WIDTH + wall_height))
        #pygame.draw.line(display, (0,255 * shade, 0), (ray, HALF_WIDTH + wall_height), (ray, HALF_WIDTH))

        ray_angle += FOV / WIDTH




'''
def draw_rays():
    ray_angle = gracz.angle - HALF_FOV + 0.0001
    for ray in range(NUM_RAYS):w
        sin_a = math.sin(ray_angle)
        cos_a = math.cos(ray_angle)


        y_hor, dy = (gracz.x_map + 1, 1) if sin_a > 0 else (gracz.y_map - 1e-6, -1) 

        depth_hor = (y_hor - gracz.y) / sin_a
        x_hor = gracz.x + depth_hor * cos_a

        delta_depth = dy / sin_a
        dx = delta_depth * cos_a

        for i in range(MAX_DEPTH):
            if mapa[int(y_hor // 50)][int(x_hor // 50)] == 1:
                break
            x_hor += dx
            y_hor += dy
            depth_hor += delta_depth



        x_vert, dx = (gracz.x_map + 1,1) if cos_a > 0 else (gracz.x_map - 1e-6, -1)

        depth_vert = (x_vert - gracz.x) / cos_a
        y_vert = gracz.y + depth_vert * sin_a

        delta_depth = dx / cos_a
        dy = delta_depth * sin_a

        for i in range(MAX_DEPTH):
            if mapa[y_vert // 50][x_vert // 50] == 1:
                break
            x_vert += dx
            y_vert += dy
            depth_vert += delta_depth

        if depth_vert < depth_hor:
            depth = depth_vert
        else:
            depth = depth_hor
        
        pygame.draw.line(display, "green", (gracz.x, gracz.y), (gracz.x + depth*cos_a, gracz.y + depth * sin_a))

        ray_angle += DELTA_ANGLE
'''


        
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill((50,50,50))
    #draw_map(mapa)
    #gracz.draw()
    gracz.move()

    draw_rays()

    # to takie coś że mniejszy ekran dajemy na większy co nie, taki dlss ale bez sztucznej inteligencji
    display.blit(pygame.transform.scale(screen, display.get_size()), (0, 0))
    pygame.display.update()
    clock.tick(60)
