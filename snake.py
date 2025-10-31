import sys
import pygame as pg
from pygame.locals import *
import random
pg.init()

# display ----------------------------

x, y = 720, 600
screen = pg.display.set_mode((x, y))

# grid ----------------------------

step = 40
grid_x, grid_y = x/step, y/step

# key ----------------------------


def get_events():
    global run, direction
    for i in pg.event.get():
        if i.type == pg.QUIT or i.type == pg.KEYDOWN and i.key == pg.K_ESCAPE:
            run = False

        if i.type == KEYDOWN:
            if i.key == K_RIGHT and not direction == 'left':
                direction = 'right'
            if i.key == K_LEFT and not direction == 'right':
                direction = 'left'
            if i.key == K_UP and not direction == 'down':
                direction = 'up'
            if i.key == K_DOWN and not direction == 'up':
                direction = 'down'

# direction ----------------------------


def check_events():

    global food, text, score
    rel = [0, 0]
    if direction == 'right':
        rel = [1, 0]
    if direction == 'left':
        rel = [-1, 0]
    if direction == 'up':
        rel = [0, -1]
    if direction == 'down':
        rel = [0, 1]

    head = snake[-1].copy()
    new_head = [head[0] + rel[0], head[1] + rel[1]]
    if new_head[0] < 0:
        new_head[0] = grid_x - 1
    if new_head[1] < 0:
        new_head[1] = grid_y - 1
    if new_head[0] > grid_x - 1:
        new_head[0] = 0
    if new_head[1] > grid_y - 1:
        new_head[1] = 0

    if new_head in snake:
        sys.exit()
    snake.append(new_head)

    if new_head == food:
        food = gen_food()
        score += 1
        text = gen_text()
    else:
        snake.pop(0)

# draw ----------------------------


def render_and_update():

    screen.fill(bg)
    for i in range(0, int(grid_x)):
        pg.draw.line(screen, pg.Color('black'), (i*step, 0), (i*step, y))

    for i in range(0, int(grid_y)):
        pg.draw.line(screen, pg.Color('black'), (0, i*step), (x, i*step))

    for i in snake:
        pg.draw.rect(screen, snake_color, [i[0]*step, i[1]*step, step, step])

    screen.blit(text, [x/2 - text.get_width()/2, 0])

    pg.draw.rect(screen, food_color, [food[0]*step, food[1]*step, step, step])
    pg.display.update()


# snake ------------------------------

snake = [[grid_x//2, grid_y//2]]
snake_color = (180, 30, 50)
direction = 'left'

# food ------------------------------

food_color = (30, 180, 60)
gen_food = lambda: [random.randint(0, int(grid_x)-1), random.randint(0, int(grid_y)-1)]
food = gen_food()

# text and score ----------------------------

font = pg.font.SysFont('Arial', 30)
score = 0
gen_text = lambda: font.render(f'Score: {score}', True, (0, 0, 0))
text = gen_text()

# main ------------------------------

bg = (150, 150, 250)
clock = pg.time.Clock()
fps = 20
run = True

while run:
    get_events()
    check_events()
    render_and_update()
    clock.tick(fps)
