import pygame
from sys import exit
from cobra import Cobra
from maça import Maça
from recursos import imagem

# Inicialização do Pygame e Configurações de Tela
pygame.init()
horizontal = 640
vertical = 480
tela = pygame.display.set_mode((horizontal, vertical))
def fimdejogo(cor_atual, vol_numerico):
    # Carregamento e Ajuste da Imagem de Fundo
    imagemmenu = pygame.image.load(imagem("imagem menu.png")).convert()
    arena = pygame.image.load(imagem("imagem menu.png")).convert()
    imagemmenu = pygame.transform.scale(imagemmenu, (horizontal, vertical))
    arena = pygame.transform.scale(arena, (horizontal, vertical))
    fonte = pygame.font.Font(None, 50)
    fonte2 = pygame.font.Font(None, 40)                         
        
    texto1 = fonte.render("Game Over", True, (255, 255, 255))
    texto2 = fonte.render("Try Again", True, (255, 255, 255))
    texto3 = fonte2.render("Exit", True, (255, 255, 255))

    textovitoria = fonte.render("Parabéns, você venceu!", True, (255, 255, 255))
    textoplay = fonte.render("Play Again", True, (255, 255, 255))
    texto3 = fonte2.render("Exit", True, (255, 255, 255))                    

    # Retângulos de colisão
    TryAgain_rect = texto2.get_rect(topleft=(270, 300))
    Exit_rect = texto3.get_rect(topleft=(270, 333))

    lista_cores = [(0, 0, 255), (255, 0, 0), (150, 150, 150)]
    cor_da_cobra_rgb = lista_cores[cor_atual]
    estado = 2
        
    # Cria a cobra e a maçã usando os dados da memória!
    cobra1 = Cobra(320, 240, 0, 20, cor_da_cobra_rgb, 0)
    maca1 = Maça(300, 200, (255, 0, 0))
    pontos = 0
        
        # try pra evita bugs
   
    
    pygame.display.set_caption("você perdeu!")
    jogo_ativo = False  # Variável para controlar o loop do jogo
    fim = True  # Variável para controlar o loop da tela de fim de jogo
    

    while fim:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if TryAgain_rect.collidepoint(event.pos):                  
                    fim = False
                    return "jogo"
                 
                    
                elif Exit_rect.collidepoint(event.pos):
                    fim = False
                    return "menu"

        # Desenhar a tela de fim de jogo
        tela.fill((0, 0, 0))
        tela.blit(imagemmenu, (0, 0))
        tela.blit(texto1, (220, 100))
        tela.blit(texto2, (270, 300))
        tela.blit(texto3, (270, 333))

        pygame.display.flip()


