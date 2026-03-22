import pygame as pg
from code.menu import Menu
from code.score import Score
from code.fase import Fase
from code.barra import Barra
from code.const import ALTURA, C_VERDE, C_VERMELHO, C_PRETO, C_BRANCO


class Jogo:

    def __init__(self, tela, fontes):
        self.tela = tela
        self.fontes = fontes

        self.menu = Menu("./asset/img/menu.png", fontes)
        self.score = Score(fontes)

        self.fases = self.criar_fases()

        self.estado = "menu"
        self.clock = pg.time.Clock()

    def criar_fases(self):
        return [
            Fase(1, "./asset/img/fase1.png", "./asset/img/bolaagua.png", 3),
            Fase(2, "./asset/img/fase2.png", "./asset/img/bolazaul.png", 3),
            Fase(3, "./asset/img/fase3.png", "./asset/img/bolafogo.png", 4)
        ]

    def run(self):

        rodando = True

        while rodando:

            if self.estado == "menu":

                self.menu.mostrar(self.tela)

                for evento in pg.event.get():

                    if evento.type == pg.QUIT:
                        rodando = False

                    escolha = self.menu.navegar_op(evento)

                    if escolha == "jogar":
                        pg.mixer.music.stop()
                        self.jogar()

                    elif escolha == "score":
                        self.score.mostrar_pontuacao(self.tela)
                        pg.time.wait(2000)

                    elif escolha == "sair":
                        rodando = False

            self.clock.tick(60)

        pg.quit()

    def jogar(self):

        self.fases = self.criar_fases()

        barra = Barra()
        pontos = 0

        pg.mixer.music.load("./asset/sound/game.wav")
        pg.mixer.music.set_volume(0.5)
        pg.mixer.music.play(-1)

        for fase in self.fases:

            jogando = True

            while jogando:

                for evento in pg.event.get():
                    if evento.type == pg.QUIT:
                        return

                teclas = pg.key.get_pressed()
                barra.movimento(teclas)

                pontos += fase.atualizar(barra)

                # perdeu a bola
                if fase.bola.y >= ALTURA:

                    self.tela_game_over(pontos)

                    self.score.add("Jogador", pontos)

                    pg.mixer.music.load("./asset/sound/menu.mp3")
                    pg.mixer.music.play(-1)

                    return

                # venceu a fase
                if len(fase.blocos) == 0:

                    texto = self.fontes["menu"].render("Próxima Fase...", True, (255,255,255))
                    self.tela.blit(texto, (200,150))
                    pg.display.update()

                    pg.time.wait(5000)

                    jogando = False

                fase.draw(self.tela)
                barra.draw(self.tela)

                self.tela.blit(
                    self.fontes["info"].render(
                        f"Pontuação: {pontos}", True, C_VERDE),
                    (10, 10)
                )

                pg.display.update()
                self.clock.tick(60)

        # venceu o jogo inteiro
        self.tela_vitoria(pontos)

        self.score.add("Jogador", pontos)

        pg.mixer.music.load("./asset/sound/menu.mp3")
        pg.mixer.music.play(-1)

    def tela_game_over(self, pontos):

        self.tela.fill((C_PRETO))

        texto = self.fontes["menu"].render("GAME OVER", True, C_VERMELHO)
        self.tela.blit(texto, (180,120))

        score = self.fontes["aluno"].render(f"Pontos: {pontos}", True, C_VERMELHO)
        self.tela.blit(score, (210,200))

        pg.display.update()

        pg.time.wait(3000)

    def tela_vitoria(self, pontos):

        self.tela.fill((C_VERDE))

        texto = self.fontes["menu"].render("VOCÊ VENCEU!", True, C_PRETO)
        self.tela.blit(texto, (140,120))

        score = self.fontes["aluno"].render(f"Pontos: {pontos}", True, C_BRANCO)
        self.tela.blit(score, (210,200))

        pg.display.update()

        pg.time.wait(3000)