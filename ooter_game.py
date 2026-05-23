from pygame import *
import random
score = 0
lost = 0
class GameSprite(sprite.Sprite):
    def __init__(self, image_, speed, rect_y, rect_x, size_x, size_y):
        super().__init__()
        self.image = transform.scale(image.load(image_),(size_x, size_y))
        self.speed = speed
        self.rect = self.image.get_rect()
        self.rect.y = rect_y
        self.rect.x = rect_x
    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

class Enemy(GameSprite):
    def update(self):
        self.rect.y += self.speed
        global lost
        global score
        if self.rect.y > win_up:
            self.rect.y = 0
            self.rect.x = random.randint(80, win_up - 80)
            lost += 1


class Player(GameSprite):
    def update(self):
        keys_pressed = key.get_pressed()
        if keys_pressed[K_a] and self.rect.x > 5:
            self.rect.x -= self.speed
        if keys_pressed[K_d] and self.rect.x < 635:
            self.rect.x += self.speed
    def fire(self):
        bullet = Bullet("bullet.png", 15, self.rect.top , self.rect.centerx, 15, 20)
        bullets.add(bullet)


class Bullet(GameSprite):
    def update(self):
        self.rect.y -= self.speed
        if self.rect.y < 0:
            self.kill()
        


win_width = 700
win_up = 500
window = display.set_mode((win_width , win_up))
display.set_caption("шутер")
background = transform.scale(image.load("mirage.jpg"),(700 , 500))
boat = Player("m0NESY.png", 5, 420, 317, 95, 75)
AWP = Player("AWP.png", 5, 420, 317, 65, 75)
monsters = sprite.Group()
bullets = sprite.Group()


for i in range(1,6):
    monster = Enemy('donk.png', 2, random.randint(0, 25), random.randint(80, win_width - 80), 90, 60)
    monsters.add(monster)

clock = time.Clock()
fps = 60
mixer.init()
mixer.music.load("space.ogg")
mixer.music.play(-1)
bullet_sound = mixer.Sound("fire.ogg")
game = True
finish = False

font.init()
font1 = font.SysFont('Artial', 36)
font2 = font.SysFont("Artial", 100)
win = font2.render("YOU WIN!", True, (255, 215, 0))
lose = font2.render("YOU LOSE!", True, (255, 0, 0))

while game:
    for e in event.get():
        if e.type == QUIT:
            game = False
        elif e.type == KEYDOWN:
            if e.ke == K_SPACE:
                boat.fire()
                bullet_sound.play()
    if finish != True:
        window.blit(background, (0, 0))
        monsters.draw(window)
        monsters.update()
        boat.reset()
        boat.update()  
        AWP.reset()
        AWP.update()
        bullets.update()
        bullets.draw(window)
        if sprite.groupcollide(monsters, bullets, True, True):
            score += 1
            monster = Enemy('donk.png', 2, random.randint(0, 25), random.randint(80, win_width - 80), 90, 60)
            monsters.add(monster)

        if lost >= 9:
            window.blit(lose, (200, 400))
            finish = True

        if score >= 30 and lost < 10:
            finish = True
            window.blit(win, (200, 400))
        
        text_score = font1.render("Счет:" + str(score), 1, (255,255,255))
        window.blit(text_score, (10, 20))
        text_lose = font1.render("Пропущенно:" + str(lost), 1, (255,255,255))
        window.blit(text_lose, (10, 50))
    else: 
        if e.type == KEYDOWN and e.key == K_r:
            finish = False
            lost = 0
            score = 0
            for a in monsters:
                a.kill()
            for a in bullets:
                a.kill()
            
            for i in range(1,6):
                monster = Enemy('donk.png', 2, random.randint(0, 25), random.randint(80, win_width - 80), 90, 60)
                monsters.add(monster)
    display.update()
    clock.tick(fps)