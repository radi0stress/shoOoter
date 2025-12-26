# Create your own shooter
from pygame import *
from random import randint
import time as t
window = display.set_mode((700, 500))
display.set_caption('Shooter')
bg = transform.scale(image.load('bg.jpg'), (700, 500))
# Music
mixer.init()
mixer.music.load('space.ogg')
mixer.music.play()
fire_sound = mixer.Sound('fire.ogg')
# Class GameSprite
class GameSprite(sprite.Sprite):
   def __init__(self, player_image, player_x, player_y, size_x, size_y, player_speed):
       super().__init__()
       self.image = transform.scale(image.load(player_image), (size_x, size_y))   
       self.speed = player_speed
       self.rect = self.image.get_rect()
       self.rect.x = player_x
       self.rect.y = player_y
   def reset(self):
       window.blit(self.image, (self.rect.x, self.rect.y))
class Player(GameSprite):
    def update(self):
        keys = key.get_pressed()
        if keys[K_LEFT] and self.rect.x > 0:
            self.rect.x -= self.speed
        if keys[K_RIGHT] and self.rect.x < 700 - 65:
            self.rect.x += self.speed
    def fire(self):
        bullet = Bullet('bullet.png', self.rect.centerx, self.rect.top, 15, 20, 15)
        bullets.add(bullet)
lost = 0 # alien
class Enemy(GameSprite):
    def update(self):
        global lost
        self.rect.y += self.speed
        if self.rect.y > 500:
            self.rect.y = 0
            self.rect.x = randint(0, 700 - 80)
            lost = lost + 1
class Asteroid(GameSprite):
    def update(self):
        self.rect.y += self.speed
        if self.rect.y > 500:
            self.rect.y = 0
            self.rect.x = randint(0, 700 - 80)
class Bullet(GameSprite):
    def update(self):
        self.rect.y -= self.speed
        if self.rect.y < 0:
            self.kill()
# Monster
alien1 = Enemy('ufoO.png', randint(0, 700 - 80), -40, 80, 50, randint(1, 2))
alien2 = Enemy('ufoO.png', randint(0, 700 - 80), -40, 80, 50, randint(1, 2))
alien3 = Enemy('ufoO.png', randint(0, 700 - 80), -40, 80, 50, randint(1, 2))
alien4 = Enemy('ufoO.png', randint(0, 700 - 80), -40, 80, 50, randint(1, 2))
alien5 = Enemy('ufoO.png', randint(0, 700 - 80), -40, 80, 50, randint(1, 2))
# Bullet group
bullets = sprite.Group()
# Monster Group
aliens = sprite.Group()
aliens.add(alien1)
aliens.add(alien2)
aliens.add(alien3)
aliens.add(alien4)
aliens.add(alien5)
# Asteroid
asteroid1 = Asteroid('asteroid.png', randint(0, 260), -40, 80, 50, randint(1, 2))
asteroid2 = Asteroid('asteroid.png', randint(0, 260), -40, 80, 50, randint(1, 2))
asteroid3 = Asteroid('asteroid.png', randint(0, 260), -40, 80, 50, randint(1, 2))
# Asteroid Group
asteroids = sprite.Group()
asteroids.add(asteroid1)
asteroids.add(asteroid2)
asteroids.add(asteroid3)
ship = Player('plane.png', 5, 400, 90, 110, 10)
# Font
font.init()
font2 = font.Font(None, 36)
score = 0 # total musuh ditembak
clock = time.Clock()
FPS = 60
finish = False
# Bullet
ammo = 5
reloading = False
reload_time = 0
# Loop Game
run = True
while run:
    clock.tick(FPS)
    # Mendeteksi Event
    for e in event.get():
        if e.type == QUIT:
            run = False
        elif e.type == KEYDOWN:
            if e.key == K_SPACE:
                if ammo > 0 and reloading != True:
                    ship.fire()
                    fire_sound.play()
                    ammo -= 1
    # Meletakkan Aset dan Objek
    if not finish:
        # Reload detect
        if ammo == 0 and reloading == False:
            reloading = True
            start = t.time()
        if reloading:
            reload_time = t.time() - start
        if reload_time > 1:
            reloading = False
            reload_time = 0 
            ammo = 5
        # miss text
        text_lose = font2.render('Missed: ' + str(lost), 1, (255, 255, 255))
        # score text
        text_score = font2.render('Score: ' + str(score), 1, (255, 255, 255))
        # win detect
        if score == 10:
            finish = True
            text_win = font2.render('You win!', 1, (255, 255, 255))
            window.blit(text_win, (200, 200))
        # lose detect
        if lost > 5:
            finish = True
            text_lose = font2.render('You lose!', 1, (255, 255, 255))
            window.blit(text_lose, (200, 200))
        # collide detect
        collides = sprite.groupcollide(bullets, aliens, True, True)
        if collides:
            alien = Enemy('ufoO.png', randint(0, 620), -40, 80, 50, randint(1, 5))
            aliens.add(alien)
            score += 1
        # collide detect
        if sprite.spritecollide(ship, aliens, False):
            finish = True
            text_lose = font2.render('You lose!', 1, (255, 255, 255))
            window.blit(text_lose, (200, 200))
        # Asteroid collide
        if sprite.spritecollide(ship, asteroids, True):
            finish = True
            text_win = font2.render('You lose!', 1, (255, 255, 255))
            window.blit(text_win, (200, 200))
        window.blit(bg, (0,0))
        ship.reset()
        ship.update()
        aliens.draw(window)
        aliens.update()
        asteroids.draw(window)
        asteroids.update()

        window.blit(text_lose, (10, 20)) # Tampil total miss
        window.blit(text_score, (10, 50))
        bullets.draw(window)
        bullets.update()
    display.update()
