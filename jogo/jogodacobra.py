# ==========================================
# 1. IMPORTAÇÕES DE MÓDULOS E ARQUIVOS
# ==========================================
from menu import menu,cor_atual, vol_numerico
from Jogo import loopjogo,vitoriiaa
from fimdejogo import fimdejogo

import pygame
from sys import exit
from cobra import Cobra
from maça import Maça
from recursos import imagem as caminho_imagem


# ==========================================
# 2. CONFIGURAÇÕES INICIAIS DO PYGAME
# ==========================================

pygame.init()
if not pygame.mixer.get_init():
	pygame.mixer.init()

fps = pygame.time.Clock()

horizontal = 640
vertical = 480
tela = pygame.display.set_mode((horizontal, vertical))
pygame.display.set_caption("Jogo da Cobra")
imagem_fundo = pygame.image.load(caminho_imagem("imagem menu.png")).convert()
imagem_fundo = pygame.transform.scale(imagem_fundo, (horizontal, vertical))

# ==========================================    
# 4. GERENCIADOR DE ESTADOS (O Super Loop Principal)
# ==========================================


    
estado_do_jogo = "menu"

while True:
	if estado_do_jogo == "menu":
		cor_atual, vol_numerico = menu(tela, cor_atual, vol_numerico)
		estado_do_jogo = "jogo"
	elif estado_do_jogo == "jogo":
		resultado = loopjogo(tela, cor_atual, vol_numerico)
		estado_do_jogo = "fim" if resultado == 2 else "vitoria"
	elif estado_do_jogo == "fim":
		estado_do_jogo = fimdejogo(cor_atual, vol_numerico)
	elif estado_do_jogo == "vitoria":
		estado_do_jogo = vitoriiaa(tela, cor_atual, vol_numerico)