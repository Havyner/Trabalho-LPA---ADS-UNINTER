import pygame as pg
from code.objetos import Objetos
from code.const import LARGURA,ALTURA,C_VERMELHO

class Barra(Objetos):

    def __init__(self):
        super().__init__(LARGURA//2 - 50,ALTURA-30)
        self.largura = 100
        self.altura = 10
        self.velocidade = 7

    def movimento(self,teclas):

        if teclas[pg.K_LEFT] and self.x > 0:
            self.x -= self.velocidade

        if teclas[pg.K_RIGHT] and self.x < LARGURA - self.largura:
            self.x += self.velocidade

    def rect(self):
        return pg.Rect(self.x,self.y,self.largura,self.altura)

    def draw(self,tela):
        pg.draw.rect(tela,C_VERMELHO,self.rect())