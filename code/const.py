import pygame as pg

# Constantes
# TAMANHO TELA
LARGURA = 576
ALTURA = 324

# CORES
C_BRANCO = (255, 255, 255)
C_AMARELOCLA = (238, 255, 121)
C_AMARELO = (255, 204, 27)
C_VERDE = (90, 245, 12)
C_VERMELHO = (245, 0, 0)
C_PRETO = (0, 0, 0)

# FONTES (inicializadas depois de pg.init)
def carregar_fontes():
    return {
        "menu": pg.font.SysFont("Comic Sans", 40),
        "nome": pg.font.SysFont("Comic Sans", 70),
        "info": pg.font.SysFont("Arial", 14),
        "aluno": pg.font.SysFont("Arial", 20),
    }