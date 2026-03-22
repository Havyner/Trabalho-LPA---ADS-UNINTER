import pygame as pg
from code.const import LARGURA, ALTURA, C_VERDE, C_AMARELO, C_BRANCO, C_AMARELOCLA

class Menu:
    def __init__(self, fundo_img, fontes):
        self.fontes = fontes
        self.fundo = pg.image.load(fundo_img)
        self.fundo = pg.transform.scale(self.fundo, (LARGURA, ALTURA))
        self.op = 0
        self.ops = ["JOGAR", "SCORE", "SAIR"]

        pg.mixer.music.load("./asset/sound/menu.mp3")
        pg.mixer.music.set_volume(0.5)
        pg.mixer.music.play(-1)

    def mostrar(self, tela):
        tela.blit(self.fundo, (0, 0))
        nome_aluno = self.fontes["aluno"].render("Havyner Siqueira RU: 5079616", True, C_VERDE)
        tela.blit(nome_aluno, (LARGURA // 2 - 100, 20))
        titulo = self.fontes["nome"].render("Bate Blocos", True, C_AMARELO)
        tela.blit(titulo, (LARGURA // 2 - 180, 70))
        info = self.fontes["info"].render("Movimente as setas para direita e esquerda para movimentar a barra", True, C_VERDE)
        tela.blit(info, (LARGURA // 2 - 160, 300))
        for i, texto in enumerate(self.ops):
            selecionar = C_AMARELOCLA if i == self.op else C_BRANCO
            tela.blit(self.fontes["menu"].render(texto, True, selecionar),
                      (LARGURA // 2 - 60, 170 + 40 * i))
        pg.display.update()

    def navegar_op(self, evento):
        if evento.type == pg.KEYDOWN:
            if evento.key == pg.K_UP:
                self.op = (self.op - 1) % len(self.ops)
            elif evento.key == pg.K_DOWN:
                self.op = (self.op + 1) % len(self.ops)
            elif evento.key == pg.K_RETURN:
                return self.ops[self.op].lower()
        return None