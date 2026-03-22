import pygame as pg
from code.objetos import Objetos
from code.const import C_AMARELO

class Blocos(Objetos):

    def __init__(self,x,y):
        super().__init__(x,y)
        self.largura = 60
        self.altura = 20

    def rect(self):
        return pg.Rect(self.x,self.y,self.largura,self.altura)

    def draw(self,tela):
        pg.draw.rect(tela,C_AMARELO,self.rect())