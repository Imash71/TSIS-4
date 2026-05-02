import pygame

import random

import json

import os

pygame.init()

WIDTH, HEIGHT = 600, 600

CELL = 20

screen = pygame.display.set_mode((WIDTH, HEIGHT))

pygame.display.set_caption("TSIS2 Snake")

clock = pygame.time.Clock()

font = pygame.font.SysFont("Arial", 24)

# ---------------- SETTINGS ----------------

SETTINGS_FILE = "settings.json"

settings = {

    "sound": True,

    "grid": True

}

if os.path.exists(SETTINGS_FILE):
    with open(SETTINGS_FILE, "r") as f:
        settings = json.load(f)


def save_settings():
    with open(SETTINGS_FILE, "w") as f:
        json.dump(settings, f)


# ---------------- GAME STATE ----------------

snake = [(100, 100)]

dx = CELL

dy = 0

food_x = random.randint(0, (WIDTH // CELL) - 1) * CELL

food_y = random.randint(0, (HEIGHT // CELL) - 1) * CELL

score = 0

game_over = False

state = "menu"


# ---------------- FUNCTIONS ----------------

def spawn_food():
    return (

        random.randint(0, (WIDTH // CELL) - 1) * CELL,

        random.randint(0, (HEIGHT // CELL) - 1) * CELL

    )


def reset_game():
    global snake, dx, dy, score, game_over, food_x, food_y

    snake = [(100, 100)]

    dx = CELL

    dy = 0

    score = 0

    game_over = False

    food_x, food_y = spawn_food()


def draw_grid():
    for x in range(0, WIDTH, CELL):
        pygame.draw.line(screen, (40, 40, 40), (x, 0), (x, HEIGHT))

    for y in range(0, HEIGHT, CELL):
        pygame.draw.line(screen, (40, 40, 40), (0, y), (WIDTH, y))


# ---------------- MAIN LOOP ----------------

running = True

while running:

    clock.tick(10)

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            # -------- MENU --------

            if state == "menu":

                if event.key == pygame.K_SPACE:
                    reset_game()

                    state = "game"

                if event.key == pygame.K_s:
                    state = "settings"

            # -------- SETTINGS --------

            elif state == "settings":

                if event.key == pygame.K_m:
                    save_settings()

                    state = "menu"

                if event.key == pygame.K_g:
                    settings["grid"] = not settings["grid"]

                if event.key == pygame.K_o:
                    settings["sound"] = not settings["sound"]

            # -------- GAME --------

            elif state == "game":

                if event.key == pygame.K_LEFT and dx == 0:
                    dx = -CELL

                    dy = 0

                if event.key == pygame.K_RIGHT and dx == 0:
                    dx = CELL

                    dy = 0

                if event.key == pygame.K_UP and dy == 0:
                    dx = 0

                    dy = -CELL

                if event.key == pygame.K_DOWN and dy == 0:
                    dx = 0

                    dy = CELL

                if game_over and event.key == pygame.K_r:
                    reset_game()

    # ---------------- GAME LOGIC ----------------

    if state == "game" and not game_over:

        head_x, head_y = snake[0]

        new_head = (head_x + dx, head_y + dy)

        # wall

        if (

                new_head[0] < 0 or new_head[1] < 0

                or new_head[0] >= WIDTH or new_head[1] >= HEIGHT

        ):
            game_over = True

        # self collision

        if new_head in snake:
            game_over = True

        snake.insert(0, new_head)

        # food

        if new_head == (food_x, food_y):

            score += 10

            food_x, food_y = spawn_food()

        else:

            snake.pop()

    # ---------------- DRAW ----------------

    if state == "menu":

        screen.fill((0, 0, 0))

        screen.blit(font.render("SNAKE GAME", True, (0, 255, 0)), (200, 200))

        screen.blit(font.render("SPACE - PLAY", True, (255, 255, 255)), (190, 270))

        screen.blit(font.render("S - SETTINGS", True, (255, 255, 255)), (190, 320))

    elif state == "settings":

        screen.fill((30, 30, 30))

        screen.blit(font.render("SETTINGS", True, (255, 255, 255)), (220, 180))

        screen.blit(font.render(f"G - GRID: {settings['grid']}", True, (255, 255, 255)), (170, 250))

        screen.blit(font.render(f"O - SOUND: {settings['sound']}", True, (255, 255, 255)), (170, 300))

        screen.blit(font.render("M - BACK", True, (255, 255, 255)), (200, 380))

    elif state == "game":

        screen.fill((0, 0, 0))

        if settings["grid"]:
            draw_grid()

        # snake

        for x, y in snake:
            pygame.draw.rect(screen, (0, 255, 0), (x, y, CELL, CELL))

        # food

        pygame.draw.rect(screen, (255, 0, 0), (food_x, food_y, CELL, CELL))

        # score

        screen.blit(font.render(f"Score: {score}", True, (255, 255, 255)), (10, 10))

        # game over

        if game_over:
            screen.blit(font.render("GAME OVER - R TO RESTART", True, (255, 0, 0)), (100, 280))

    pygame.display.update()

pygame.quit()

import pygame

import random

import json

import os

pygame.init()

WIDTH, HEIGHT = 600, 600

CELL = 20

screen = pygame.display.set_mode((WIDTH, HEIGHT))

pygame.display.set_caption("TSIS2 Snake")

clock = pygame.time.Clock()

font = pygame.font.SysFont("Arial", 24)

# ---------------- SOUND ----------------

eat_sound = pygame.mixer.Sound("assets/eat.wav")

gameover_sound = pygame.mixer.Sound("assets/gameover.wav")

# ---------------- SETTINGS ----------------

SETTINGS_FILE = "settings.json"

settings = {

    "sound": True,

    "grid": True

}

if os.path.exists(SETTINGS_FILE):
    with open(SETTINGS_FILE, "r") as f:
        settings = json.load(f)


def save_settings():
    with open(SETTINGS_FILE, "w") as f:
        json.dump(settings, f)


# ---------------- GAME ----------------

snake = [(100, 100)]

dx = CELL

dy = 0

food_x = random.randint(0, (WIDTH // CELL) - 1) * CELL

food_y = random.randint(0, (HEIGHT // CELL) - 1) * CELL

score = 0

game_over = False

state = "menu"


# ---------------- FUNCTIONS ----------------

def spawn_food():
    return (

        random.randint(0, (WIDTH // CELL) - 1) * CELL,

        random.randint(0, (HEIGHT // CELL) - 1) * CELL

    )


def reset_game():
    global snake, dx, dy, score, game_over, food_x, food_y

    snake = [(100, 100)]

    dx = CELL

    dy = 0

    score = 0

    game_over = False

    food_x, food_y = spawn_food()


def draw_grid():
    for x in range(0, WIDTH, CELL):
        pygame.draw.line(screen, (40, 40, 40), (x, 0), (x, HEIGHT))

    for y in range(0, HEIGHT, CELL):
        pygame.draw.line(screen, (40, 40, 40), (0, y), (WIDTH, y))


# ---------------- LOOP ----------------

running = True

while running:

    clock.tick(10)

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            # MENU

            if state == "menu":

                if event.key == pygame.K_SPACE:
                    reset_game()

                    state = "game"

                if event.key == pygame.K_s:
                    state = "settings"

            # SETTINGS

            elif state == "settings":

                if event.key == pygame.K_m:
                    save_settings()

                    state = "menu"

                if event.key == pygame.K_g:
                    settings["grid"] = not settings["grid"]

                if event.key == pygame.K_o:
                    settings["sound"] = not settings["sound"]

            # GAME

            elif state == "game":

                if event.key == pygame.K_LEFT and dx == 0:
                    dx = -CELL

                    dy = 0

                if event.key == pygame.K_RIGHT and dx == 0:
                    dx = CELL

                    dy = 0

                if event.key == pygame.K_UP and dy == 0:
                    dx = 0

                    dy = -CELL

                if event.key == pygame.K_DOWN and dy == 0:
                    dx = 0

                    dy = CELL

                if game_over and event.key == pygame.K_r:
                    reset_game()

    # ---------------- GAME LOGIC ----------------

    if state == "game" and not game_over:

        head_x, head_y = snake[0]

        new_head = (head_x + dx, head_y + dy)

        # wall

        if (

                new_head[0] < 0 or new_head[1] < 0

                or new_head[0] >= WIDTH or new_head[1] >= HEIGHT

        ):

            game_over = True

            if settings["sound"]:
                gameover_sound.play()

        # self

        if new_head in snake:

            game_over = True

            if settings["sound"]:
                gameover_sound.play()

        snake.insert(0, new_head)

        # food

        if new_head == (food_x, food_y):

            score += 10

            food_x, food_y = spawn_food()

            if settings["sound"]:
                eat_sound.play()

        else:

            snake.pop()

    # ---------------- DRAW ----------------

    if state == "menu":

        screen.fill((0, 0, 0))

        screen.blit(font.render("SNAKE GAME", True, (0, 255, 0)), (200, 200))

        screen.blit(font.render("SPACE - PLAY", True, (255, 255, 255)), (190, 270))

        screen.blit(font.render("S - SETTINGS", True, (255, 255, 255)), (190, 320))

    elif state == "settings":

        screen.fill((30, 30, 30))

        screen.blit(font.render("SETTINGS", True, (255, 255, 255)), (220, 180))

        screen.blit(font.render(f"G - GRID: {settings['grid']}", True, (255, 255, 255)), (170, 250))

        screen.blit(font.render(f"O - SOUND: {settings['sound']}", True, (255, 255, 255)), (170, 300))

        screen.blit(font.render("M - BACK", True, (255, 255, 255)), (200, 380))

    elif state == "game":

        screen.fill((0, 0, 0))

        if settings["grid"]:
            draw_grid()

        for x, y in snake:
            pygame.draw.rect(screen, (0, 255, 0), (x, y, CELL, CELL))

        pygame.draw.rect(screen, (255, 0, 0), (food_x, food_y, CELL, CELL))

        screen.blit(font.render(f"Score: {score}", True, (255, 255, 255)), (10, 10))

        if game_over:
            screen.blit(font.render("GAME OVER - R TO RESTART", True, (255, 0, 0)), (100, 280))

    pygame.display.update()

pygame.quit()
