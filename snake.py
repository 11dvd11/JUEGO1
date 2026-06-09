from pygame import *
from random import *
import pygame

pygame.init()

largo = 665
ancho = 665

ventana = display.set_mode((largo, ancho))
pygame.display.set_caption("Snake")

background = transform.scale(image.load("fondo.png"), (665, 665))


class GameSprite(sprite.Sprite):
    def __init__(self, imagen, x, y, velocidad):
        super().__init__()
        self.image = transform.scale(image.load(imagen), (65, 65))
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.speed = velocidad


class Snake(GameSprite):
    def __init__(self, imagen, x, y, velocidad):
        super().__init__(imagen, x, y, velocidad)
        self.direction = "right"

    def update(self):
        if self.direction == "right":
            self.rect.x += self.speed
        if self.direction == "left":
            self.rect.x -= self.speed
        if self.direction == "up":
            self.rect.y -= self.speed
        if self.direction == "down":
            self.rect.y += self.speed


class Manzana(GameSprite):
    pass


# objetos
personaje = Snake("sn.png", 200, 200, 3)
manzana = Manzana("m.png", 300, 200, 3)
cuerpo_img = GameSprite("s.png", 0, 0, 0)

cuerpo = []

clock = time.Clock()

game = True
puntos = 0

while game:

    ventana.blit(background, (0, 0))

    for e in event.get():
        if e.type == QUIT:
            game = False

        if e.type == KEYDOWN:
            if e.key == K_LEFT:
                personaje.direction = "left"
            if e.key == K_RIGHT:
                personaje.direction = "right"
            if e.key == K_UP:
                personaje.direction = "up"
            if e.key == K_DOWN:
                personaje.direction = "down"

    # posición anterior de la cabeza
    prev = (personaje.rect.x, personaje.rect.y)

    # mover cabeza
    personaje.update()

   
    cuerpo.insert(0, prev)

    
    if len(cuerpo) > puntos * 5:
        cuerpo.pop()

    
    if personaje.rect.colliderect(manzana.rect):
        puntos += 1
        manzana.rect.x = randint(0, largo - 65)
        manzana.rect.y = randint(0, ancho - 65)

    
    if (personaje.rect.x <= 0 or personaje.rect.x >= largo - 65 or
        personaje.rect.y <= 0 or personaje.rect.y >= ancho - 65):
        game = False

    
    for segmento in cuerpo:
        if personaje.rect.x == segmento[0] and personaje.rect.y == segmento[1]:
            game = False

    
    for x, y in cuerpo:
        ventana.blit(cuerpo_img.image, (x, y))

    
    ventana.blit(manzana.image, (manzana.rect.x, manzana.rect.y))
    ventana.blit(personaje.image, (personaje.rect.x, personaje.rect.y))

    
    font = pygame.font.Font(None, 36)
    text = font.render(f"Puntos: {puntos}", True, (255, 255, 255))
    ventana.blit(text, (10, 10))

    display.update()
    clock.tick(60)

quit()