import pygame as pg
from code.const import C_PRETO, C_VERDE, LARGURA, C_BRANCO

class Score:
    def __init__(self, fontes):
        self.fontes = fontes
        self.pontuacao = []

    def add(self, nome, pontos):
        self.pontuacao.append((nome, pontos))

    def mostrar_pontuacao(self, tela):
        tela.fill(C_PRETO)
        titulo = self.fontes["menu"].render("PONTUAÇÃO", True, C_VERDE)
        tela.blit(titulo, (LARGURA//2-100, 50))
        for i, (nome, pontos) in enumerate(self.pontuacao[-5:]):
            texto = self.fontes["aluno"].render(f"{nome}: {pontos}", True, C_BRANCO)
            tela.blit(texto, (LARGURA//2-100, 150 + i*40))
        pg.display.update()