import pygame
import random
from sys import exit
from cobra import Cobra
from maça import Maça
from recursos import imagem as caminho_imagem, som as caminho_som, som

pygame.init()

fps = pygame.time.Clock()
# Carrega a imagem da arena para o jogo rodar
imagem_fundo = pygame.image.load(caminho_imagem("arena2.png")).convert()
imagem_fundo = pygame.transform.scale(imagem_fundo, (640, 480))
horizontal = 640
vertical = 480
tela = pygame.display.set_mode((horizontal, vertical))

# Carrega os efeitos sonoros da gameplay 
try:
    coin = pygame.mixer.Sound(caminho_som("coin.mp3"))
    soundfim = pygame.mixer.Sound(caminho_som("smw_lost_a_life.mp3"))
except pygame.error:
    coin = None
    soundfim = None

try:
    somdaopcao = pygame.mixer.Sound(som("Som de Clique retro do videogame Efeito e Vinhetas AMC.mp3"))
except pygame.error:
    somdaopcao = None

def tocar_som():
    if somdaopcao is not None:
        somdaopcao.play()


# --- TELA 1: DO JOGO DA COBRA ---
def loopjogo(tela, cor_atual, vol_numerico):
    global jogo_ativo
    jogo_ativo = True
    jogo_pause = False
    fonte = pygame.font.Font(None, 40)
    
    # Traduz o índice (0, 1, 2) na cor RGB da cobra
    libera_dourado = [255, 215, 0]

    lista_cores = [(0, 0, 255), (57, 255, 20), (255, 69, 0),(libera_dourado)]
    cor_da_cobra_rgb = lista_cores[cor_atual]
    
    # Cria a cobra e a maçã
    cobra1 = Cobra(320, 240, 0, 20, cor_da_cobra_rgb, 0)
    maca1 = Maça(300, 200, (255, 0, 0))
    pontos = 0
    
    try:
        pygame.mixer.music.load(caminho_som("Super Mario World  Athletic Theme  1 Hour.mp3"))
        pygame.mixer.music.set_volume(vol_numerico)
        pygame.mixer.music.play(-1)
    except pygame.error as erro:
        print(f"Erro ao carregar a música do jogo: {erro}")

    while jogo_ativo:
        fps.tick(15)
        tela.fill((0, 0, 0))
        tela.blit(imagem_fundo, (0, 0))
        
        texto1 = fonte.render(f"{pontos}", True, (255, 255, 255))
        tela.blit(texto1, (60, 10))
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
            cobra1.controle(event)
            
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    tocar_som()
                    jogo_pause = not jogo_pause

        if jogo_pause:
             pygame.mixer.music.pause()
        else:
            pygame.mixer.music.unpause()

        if jogo_pause:
            
            texto_pause = fonte.render("JOGO PAUSADO", True, (255, 255, 0))
            texto_sub = fonte.render("Aperte ESC para retornar", True, (255, 255, 255))
        
            tela.blit(texto_pause, (220, 200))
            tela.blit(texto_sub, (180, 250))


          
            pygame.display.update()
            
            # O comando mágico para esquecer o que está embaixo e voltar pro topo
            continue 

        cobra1.desenhar(tela)
        maca1.desenhar(tela)
        # SE MORRER: Para tudo e manda para o estado 2 (Fim de Jogo)
        if cobra1.borda(horizontal, vertical) or cobra1.colisão_propria():
            if soundfim is not None: soundfim.play()
            pygame.mixer.music.stop()
            return 2

        if cobra1.colisão(maca1):
            if coin is not None: coin.play()
            pontos += 1
            cobra1.crescer()
            maca1.reposicionar(horizontal, vertical, cobra1, random)

        # SE GANHAR: Para tudo e manda para o estado 3 (Vitória)
        if pontos == 50:
            pygame.mixer.music.stop()
            jogo_ativo = False
            return "vitoria"
        
        
        cobra1.update()  
       
        pygame.display.update()
        
    

# --- TELA 3: DE VITÓRIA ---
def vitoriiaa(tela,cor_atual, vol_numerico):
    global vitoria, jogo_ativo
    vitoria = True
    
    try:
        pygame.mixer.music.load(caminho_som("Super Mario World Music_ Level Complete(MP3_160K).mp3"))
        pygame.mixer.music.set_volume(vol_numerico)
        pygame.mixer.music.play(0)
    except pygame.error as e:
        print(f"⚠️ Erro ao carregar a música de vitória: {e}")
            
    # Traduz o índice (0, 1, 2) na cor RGB da cobra
    lista_cores = [(0, 0, 255), (255, 0, 0), (150, 150, 150)]
    cor_da_cobra_rgb = lista_cores[cor_atual]
    
    # Cria a cobra e a maçã
    cobra1 = Cobra(320, 240, 0, 20, cor_da_cobra_rgb, 0)
    maca1 = Maça(300, 200, (255, 0, 0))
    pontos = 99
            
    imagemmenu = pygame.image.load(caminho_imagem("imagem menu.png")).convert()
    imagemmenu = pygame.transform.scale(imagemmenu, (horizontal, vertical))
    
    fonte_titulo = pygame.font.Font(None, 50)
    fonte_botoes = pygame.font.Font(None, 40)                    
    
    textovitoria = fonte_titulo.render("Victory!", True, (255, 255, 255))
    textovitoria2 = fonte_titulo.render("Victory!", True, (0,0,0))
    textoplay = fonte_titulo.render("Play Again", True, (255, 255, 255))
    texto_exit = fonte_botoes.render("Exit", True, (255, 255, 255))
    
    textovitoria_rect = textovitoria.get_rect(topleft=(250, 100))
    textoplay_rect = textoplay.get_rect(topleft=(270, 300)) 
    exit_rect = texto_exit.get_rect(topleft=(270, 350))

    pygame.display.set_caption("Parabéns, você venceu!")
    relogio = pygame.time.Clock()
    contador_frames = 0
    estado_texto = 0
    
    while vitoria:
        relogio.tick(60)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
                
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if textoplay_rect.collidepoint(event.pos):
                    vitoria = False
                    pygame.mixer.music.stop()
                    return "jogo"
                    
                elif exit_rect.collidepoint(event.pos):
                    vitoria = False
                    pygame.mixer.music.stop()
                    return "menu"
                    
        tela.fill((0, 0, 0))
        tela.blit(imagemmenu, (0, 0))
        tela.blit(textoplay, textoplay_rect)
        tela.blit(texto_exit, exit_rect)
               
        contador_frames += 1
        if contador_frames >= 30:
            estado_texto = 1 - estado_texto
            contador_frames = 0

        if estado_texto == 1:
            tela.blit(textovitoria, textovitoria_rect)
        else:
            tela.blit(textovitoria2, textovitoria_rect)
            
        pygame.display.flip()


