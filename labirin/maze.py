from pygame import *


window = display.set_mode((700,500))
display.set_caption("Labirin")
background = transform.scale(image.load('background.jpg'),(700, 500))

fps = time.Clock()
# mixer.init()
# mixer.music.load("jungles.ogg")
# mixer.music.play()

class GameSprite(sprite.Sprite):
    def __init__ (self,img,x,y,speed):
        super().__init__()
        self.image = transform.scale(image.load(img),(65,65))
        self.x = x
        self.y = y
        self.speed = speed
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.direction = "right"
    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))





class Player (GameSprite):
    def update(self):
        key_pressed = key.get_pressed()
        if key_pressed[K_RIGHT] and self.rect.x < 700-5:
            self.rect.x += self.speed
        if key_pressed[K_LEFT] and self.rect.x > 5 :
            self.rect.x -= self.speed
        if key_pressed[K_UP] and self.rect.y > 5:
            self.rect.y -= self.speed
        if key_pressed[K_DOWN] and self.rect.y < 500-80:
            self.rect.y += self.speed



class Wall(sprite.Sprite):
    def __init__(self,color,wall_x,wall_w,wall_h,wall_y):
        self.color = color
        self.width = wall_w
        self.height = wall_h
        self.image = Surface((self.width,self.height))
        self.image.fill(color)
        self.rect = self.image.get_rect()
        self.rect.x = wall_x
        self.rect.y = wall_y
    def draw_wall(self):
        window.blit(self.image,(self.rect.x, self.rect.y))
        










class Enemy(GameSprite):
    def update(self):
        if self.rect.x <= 470 :
            self.direction ="right"
        if self.rect.x >= 700 - 80:
            self.direction ="left"

        if self.direction == "left":
            self.rect.x -= self.speed
        else:
            self.rect.x += self.speed









game = True
finish = False
player = Player('hero.png',5,420,4)
enemy = Enemy("cyborg.png",600,320,4)

red = (255,0,0)
yellow = (255,255,0)
w1 = Wall(red,85,5,375,20)
w2 = Wall(red,85,400,5,20)
w3 = Wall(red,85,400,5,475)
w4 = Wall(yellow,185,5,375,110)
w5 = Wall(yellow,275,5,370,30)
w6 = Wall(yellow,425,5,375,110)
w6 = Wall(yellow,425,5,375,110)
w7 = Wall(yellow,365,70,5,110)

font.init()
font = font.Font(None,70)
lose = font.render("YOU LOSE", True,(255,0,0))
while game:
    window.blit(background,(0,0))

    for e in event.get():
        if e.type == QUIT:
            game = False
    
    if finish != True :
        window.blit(background,(0,0))
        w1.draw_wall()
        w2.draw_wall()
        w3.draw_wall()
        w4.draw_wall()
        w5.draw_wall()
        w6.draw_wall()
        w7.draw_wall()
        player.reset()
        player.update()
        enemy.reset()
        enemy.update()
        

        if sprite.collide_rect(player,enemy) or sprite.collide_rect(player,w2) or sprite.collide_rect(player,w1) or sprite.collide_rect(player,w3) or sprite.collide_rect(player,w4) or  sprite.collide_rect(player,w5) or  sprite.collide_rect(player,w6) or  sprite.collide_rect(player,w7) :
            finish = True
            window.blit(lose,(200,200))
            
            mixer.init()
            # mixer.music.load("Kick.ogg")
            mixer.Sound("Kick.ogg").play()
    display.update()
    fps.tick(60)
    

