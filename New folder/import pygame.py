import pygame
import random
import sys

pygame.init()
pygame.mixer.init()

# Screen settings
WIDTH = 600
HEIGHT = 800
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Ultimate Arcade Shooter")

# Colors
WHITE = (255, 255, 255)
BLUE = (50, 150, 255)
RED = (255, 50, 50)
BLACK = (0, 0, 0)
YELLOW = (255, 255, 0)

clock = pygame.time.Clock()

# Player
player_size = 50
player_x = WIDTH // 2
player_y = HEIGHT - 100
player_speed = 7

# Bullets
bullet_size = 10
bullet_speed = 10
bullets = []

# Enemies
enemy_size = 50
enemies = []
enemy_speed = 3

# Score & Level
score = 0
level = 1
font = pygame.font.SysFont("Arial", 30)

# --- SOUND EFFECTS ---
shoot_sound = pygame.mixer.Sound("shoot.wav")     # Add your own sound file
explosion_sound = pygame.mixer.Sound("explosion.wav")

# --- BACKGROUND MUSIC ---
pygame.mixer.music.load("background.mp3")         # Add your own music file
pygame.mixer.music.play(-1)  # Loop forever


def spawn_enemy():
    if len(enemies) < level + 2:
        x = random.randint(0, WIDTH - enemy_size)
        y = -enemy_size
        enemies.append([x, y])


def draw_enemies():
    for enemy in enemies:
        pygame.draw.rect(screen, RED, (enemy[0], enemy[1], enemy_size, enemy_size))


def update_enemies():
    global score, level, enemy_speed
    for enemy in enemies[:]:
        enemy[1] += enemy_speed
        if enemy[1] > HEIGHT:
            enemies.remove(enemy)
            score += 1

    # Increase difficulty every 10 points
    if score % 10 == 0 and score != 0:
        level = score // 10 + 1
        enemy_speed = 3 + level


def draw_bullets():
    for bullet in bullets:
        pygame.draw.rect(screen, YELLOW, (bullet[0], bullet[1], bullet_size, bullet_size))


def update_bullets():
    for bullet in bullets[:]:
        bullet[1] -= bullet_speed
        if bullet[1] < 0:
            bullets.remove(bullet)


def check_collisions():
    global score
    for enemy in enemies[:]:
        for bullet in bullets[:]:
            if (bullet[0] < enemy[0] + enemy_size and
                bullet[0] + bullet_size > enemy[0] and
                bullet[1] < enemy[1] + enemy_size and
                bullet[1] + bullet_size > enemy[1]):

                enemies.remove(enemy)
                bullets.remove(bullet)
                explosion_sound.play()
                score += 2
                break


def check_player_collision():
    for enemy in enemies:
        if (player_x < enemy[0] + enemy_size and
            player_x + player_size > enemy[0] and
            player_y < enemy[1] + enemy_size and
            player_y + player_size > enemy[1]):
            return True
    return False


def game_over():
    screen.fill(BLACK)
    text = font.render("GAME OVER", True, RED)
    screen.blit(text, (WIDTH//2 - 100, HEIGHT//2 - 20))
    pygame.display.update()
    pygame.time.delay(3000)
    pygame.quit()
    sys.exit()


# Game loop
running = True
while running:
    clock.tick(60)
    screen.fill(BLACK)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # Shoot bullet
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                bullets.append([player_x + player_size//2, player_y])
                shoot_sound.play()

    # Player movement
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and player_x > 0:
        player_x -= player_speed
    if keys[pygame.K_RIGHT] and player_x < WIDTH - player_size:
        player_x += player_speed

    spawn_enemy()
    update_enemies()
    update_bullets()
    check_collisions()

    if check_player_collision():
        game_over()

    # Draw everything
    pygame.draw.rect(screen, BLUE, (player_x, player_y, player_size, player_size))
    draw_enemies()
    draw_bullets()

    # Display score and level
    score_text = font.render(f"Score: {score}", True, WHITE)
    level_text = font.render(f"Level: {level}", True, WHITE)
    screen.blit(score_text, (10, 10))
    screen.blit(level_text, (10, 40))

    pygame.display.update()

pygame.quit()