import pygame as pg
from code.jogo import Jogo
from code.const import LARGURA, ALTURA, carregar_fontes

pg.init()

# Inicializa fontes
FONTES = carregar_fontes()

def main():
    tela = pg.display.set_mode((LARGURA, ALTURA))
    pg.display.set_caption("Bate Blocos")
    jogo = Jogo(tela, FONTES)
    jogo.run()

if __name__ == "__main__":
    main()