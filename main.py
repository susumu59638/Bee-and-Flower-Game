import pgzrun
from random import randint

WIDTH,HEIGHT= 600,500
TITLE = "The bee and flower game"
score = 0
gameover = False

bee = Actor("bee")
bee.pos = 100,100

flower = Actor("flower")
flower.pos = 300,300

def draw():
    screen.blit("bg",(0,0))
    bee.draw()
    flower.draw()
    screen.draw.text(f"Score: {score}", topleft = (10,10), color = "purple")

    if gameover:
        screen.clear()
        screen.fill("#ef476f")
        screen.draw.text(f"GameOver:( YOUR FINAL SCORE IS: {score}", midtop = (300,250),
                         fontsize = 40, color = "#2c2a4a")

def time_out():
    global gameover
    gameover = True

def place_flower():
    flower.x = randint(50,(WIDTH - 50))
    flower.y = randint(50,(WIDTH - 50))

def update():
    global score
    if keyboard.left:
        bee.x = bee.x - 2
    if keyboard.right:
        bee.x = bee.x + 2
    if keyboard.up:
        bee.y = bee.y - 2
    if keyboard.down:
        bee.y = bee.y + 2
    
    if bee.colliderect(flower):
        place_flower()
        score = score + 10

clock.schedule(time_out,30.0)






pgzrun.go()