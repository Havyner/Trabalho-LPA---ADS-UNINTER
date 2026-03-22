import pygame as pg

from code.objetos import Objetos
from code.const import LARGURA, ALTURA

class Bola(Objetos):
    def __init__(self, fase_img, velocidade):
        super().__init__(LARGURA // 2, ALTURA // 2)
        self.dx = velocidade
        self.dy = -velocidade
        self.img = pg.image.load(fase_img)
        self.img = pg.transform.scale(self.img, (20, 20))

    def movimento(self, ):
        self.x += self.dx
        self.y += self.dy
        if self.x <= 10 or self.x >= LARGURA - 10:
            self.dx *= -1
        if self.y <= 0:
            self.dy *= -1

    def click_barra(self, barra):
        if barra.rect().collidepoint(self.x, self.y + 10):
            self.dy *= -1

    def draw(self, tela):
        tela.blit(self.img, (self.x - self.img.get_width() // 2, self.y - self.img.get_height() // 2))