import pygame as pg
from code.const import LARGURA, ALTURA
from code.bola import Bola
from code.blocos import Blocos

class Fase:
    def __init__(self, numero, fundo_img, bola_img, velocidade):
        self.numero = numero
        self.fundo = pg.image.load(fundo_img)
        self.fundo = pg.transform.scale(self.fundo, (LARGURA, ALTURA))
        self.bola = Bola(bola_img, velocidade)
        # Cria blocos em grade (5 linhas × 8 colunas)
        self.blocos = [Blocos(j * 65 + 30, i * 25 + 30) for i in range(5) for j in range(8)]

    def atualizar(self, barra):
        """Atualiza posição da bola e verifica colisões"""
        self.bola.movimento()
        self.bola.click_barra(barra)

        pontos = 0
        # Verifica colisão da bola com blocos
        for bloco in self.blocos[:]:
            if bloco.rect().collidepoint(self.bola.x, self.bola.y):
                self.blocos.remove(bloco)
                self.bola.dy *= -1
                pontos += 10  # cada bloco vale 10 pontos
        return pontos

    def draw(self, tela):
        tela.blit(self.fundo, (0, 0))
        for bloco in self.blocos:
            bloco.draw(tela)
        self.bola.draw(tela)