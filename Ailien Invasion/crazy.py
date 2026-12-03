import math
import random
import pygame

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 500
PLAYER_START_X = 370
PLAYER_START_Y = 380
ENEMY_START_Y_MIN = 50
ENEMY_START_Y_MAX = 150
ENEMY_SPEED_X = 4
ENEMY_SPEED_Y = 40
BULLET_SPEED_Y =10
COLLISION_DISTANCE = 27

pygame.init()

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
background = pygame.image.load('background.png')
pygame.display.set_caption("Space Invaders")
icon = pygame.image.load('ufo.png')
pygame.display.set_icon(icon)
player_img = pygame.image.load('player.png')
PlayerX = PLAYER_START_X
PlayerY = PLAYER_START_Y
PlayerX_change = 0

Enemy_img = []
EnemyX = []
EnemyY = []
EnemyX_change = []
EnemyY_change = []
num_of_enemies = 6

for i in range(num_of_enemies):
    Enemy_img.append(pygame.image.load('ufo.png'))
    EnemyX.append(random.randint(0, SCREEN_WIDTH - 64))
    EnemyY.append(random.randint(ENEMY_START_Y_MIN, ENEMY_START_Y_MAX))
    EnemyX_change.append(ENEMY_SPEED_X)
    EnemyY_change.append(ENEMY_SPEED_Y)

bullet_img = pygame.image.load('bullet.png')
BulletX = 0
BulletY = PLAYER_START_Y
BulletX_change = 0
BulletY_change = BULLET_SPEED_Y
bullet_state = "ready"

score_value = 0
font = pygame.font.Font('freesansbold.ttf', 32)
textX = 10
textY = 10

over_font = pygame.font.Font('freesansbold.ttf', 64)

def show_score(x, y):
    score = font.render("Score : " + str(score_value), True, (255, 255, 255))
    screen.blit(score, (x, y))
def game_over_text():
    over_text = over_font.render("GAME OVER", True, (255, 255, 255))
    screen.blit(over_text, (200, 250))
def player(x, y):
    screen.blit(player_img, (x, y))
def enemy(x, y, i):
    screen.blit(Enemy_img[i], (x, y))
def fire_bullet(x, y):
    global bullet_state
    bullet_state = "fire"
    screen.blit(bullet_img, (x + 16, y + 10))
def is_collision(enemyX, enemyY, bulletX, bulletY):
    distance = math.sqrt(math.pow(enemyX - bulletX, 2) + math.pow(enemyY - bulletY, 2))
    return distance < COLLISION_DISTANCE

running = True 
while running:
    screen.fill((0, 0, 0))
    screen.blit(background, (0, 0))
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                PlayerX_change = -5
            if event.key == pygame.K_RIGHT:
                PlayerX_change = 5
            if event.key == pygame.K_SPACE and bullet_state == "ready":
                BulletX = PlayerX
                fire_bullet(BulletX, BulletY)

        if event.type == pygame.KEYUP and event.key in[ pygame.K_LEFT, pygame.K_RIGHT]:
                PlayerX_change = 0
    PlayerX += PlayerX_change
    PlayerX = max(0, min(PlayerX, SCREEN_WIDTH - 64))
    for i in range (num_of_enemies):
        if EnemyY[i] > 340:
            for j in range(num_of_enemies):
                EnemyY[j] = 2000
            game_over_text()
            break
         
        EnemyX[i] += EnemyX_change[i]   
        if EnemyX[i] <= 0 or EnemyX[i] >= SCREEN_WIDTH - 64:
            EnemyX_change[i] *= -1
            EnemyY[i] += EnemyY_change[i]
        if is_collision(EnemyX[i], EnemyY[i], BulletX, BulletY):
            BulletY = PLAYER_START_Y
            bullet_state = "ready"
            score_value += 1
            EnemyX[i] = random.randint(0, SCREEN_WIDTH - 64)
            EnemyY[i] = random.randint(ENEMY_START_Y_MIN, ENEMY_START_Y_MAX)
        enemy(EnemyX[i], EnemyY[i], i)
        
    if BulletY <= 0:
        BulletY = PLAYER_START_Y
        bullet_state = "ready"
    elif bullet_state == "fire":
        fire_bullet(BulletX, BulletY)
        BulletY -= BulletY_change


    player(PlayerX, PlayerY)
    show_score(textX, textY)
    pygame.display.update()

pygame.quit()