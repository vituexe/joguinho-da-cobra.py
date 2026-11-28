import pygame
from sys import exit
from recursos import imagem, som
import json


pygame.init()

# --- SISTEMA DE SALVAMENTO (JSON) ---
ARQUIVO_SAVE = "save.json"

def carregar_progresso():
    # Se o arquivo não existir (primeira vez jogando), o Python cria ele com False
    try:
        with open(ARQUIVO_SAVE, "r") as arquivo:
            return json.load(arquivo)
    except FileNotFoundError:
        dados_padrao = {"jogo_zerado": False}
        with open(ARQUIVO_SAVE, "w") as arquivo:
            json.dump(dados_padrao, arquivo)
        return dados_padrao

def salvar_progresso(dados):
    with open(ARQUIVO_SAVE, "w") as arquivo:
        json.dump(dados, arquivo, indent=4)

# --- CARREGA O PROGRESSO LOGO NA ENTRADA DO JOGO ---
progresso = carregar_progresso()
jogo_zerado_uma_vez = progresso["jogo_zerado"] # Copia o valor real do HD (True ou False)




fps = pygame.time.Clock()

# Configurações de Tela
horizontal = 640
vertical = 480
tela = pygame.display.set_mode((horizontal, vertical))

# Carregamento e Ajuste da Imagem de Fundo
imagemmenu = pygame.image.load(imagem("imagem menu.png")).convert()
imagemmenu = pygame.transform.scale(imagemmenu, (640, 480))

# CARREGAMENTO GLOBAL DO ÁUDIO (Tratamento de erro perfeito que você criou)
try:
    somdaopcao = pygame.mixer.Sound(som("Som de Clique retro do videogame Efeito e Vinhetas AMC.mp3"))
except pygame.error:
    somdaopcao = None
cor_selecionada = None
cor_atual = 0
vol_numerico = None
def tocar_som():
    if somdaopcao is not None:
        somdaopcao.play()


# =========================================================
# 1. TELA DO MENU PRINCIPAL
# =========================================================
def menu(tela,cor_atual,vol_numerico):
    global soundmenu,soundjogo
    pygame.display.set_caption("Jogo da Cobra")
    
    # 1. Fontes e Textos
    fonte = pygame.font.Font(None, 50)
    fonte2 = pygame.font.Font(None, 40)                         
    
    texto1 = fonte.render("Jogo da Cobra", True, (255, 255, 255))
    texto2 = fonte.render("Play", True, (255, 255, 255))
    texto3 = fonte2.render("Exit", True, (255, 255, 255))
    texto4 = fonte.render("Config", True, (255, 255, 255))                
    
    # 2. Retângulos de colisão posicionados exatamente onde o texto vai ficar
    jogodacobra_rect = texto1.get_rect(topleft=(195, 70))
    play_rect = texto2.get_rect(topleft=(270, 300))
    exit_rect = texto3.get_rect(topleft=(270, 380))
    config_rect = texto4.get_rect(topleft=(250, 340))

    # 3. Trilha sonora de fundo (Music protegida por try/except)
   
    try:
        soundmenu = pygame.mixer.music.load(som("Super Mario World OST  Yoshi s Island.mp3"))
        pygame.mixer.music.play(-1)
    except pygame.error:
        pass

    cor_atual = 0
    vol_numerico = vol_numerico if vol_numerico is not None else 0.3
  

    menu_ativo = True
    estado = 0
    while menu_ativo:
        fps.tick(60) 
        
        tela.blit(imagemmenu, (0, 0))
        tela.blit(texto1, (jogodacobra_rect))
        tela.blit(texto2, (play_rect))
        tela.blit(texto4, (config_rect))
        tela.blit(texto3, (exit_rect))
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()

            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                # 2. SE clicou no Play...
                if play_rect.collidepoint(event.pos):
                    tocar_som()
                    menu_ativo = False
                    
                    
                   
                    
                  #
                     
                    
                # 3. SENÃO, SE clicou no Config...
                elif config_rect.collidepoint(event.pos):
                    tocar_som()
                    cor_atual, vol_numerico = configuracao(cor_atual, vol_numerico) # Abre a função de configuração que criamos
                    pygame.display.set_caption("Jogo da Cobra") # Reseta o título ao voltar
                    
                # 4. SENÃO, SE clicou no Exit...
                elif exit_rect.collidepoint(event.pos):
                    tocar_som()
                    pygame.time.wait(300) 
                    pygame.quit()
                    exit()

        pygame.display.update()
    return cor_atual, vol_numerico, 
   
    
# =========================================================
# 2. TELA DE CONFIGURAÇÕES
# =========================================================

def configuracao(cor_atual,vol_numerico):
    global menu_ativo
    pygame.display.set_caption("Configurações")
    
    # 1. Fontes e Textos
    fonte = pygame.font.Font(None, 50)
    fonte2 = pygame.font.Font(None, 120)                         
    fontevol = pygame.font.Font(None, 35)
    
    textoconfig = fonte.render("Config", True, (255, 255, 255))
    textosound = fonte.render("Sound", True, (255, 255, 255))
    textosetaback = fonte2.render("< ", True, (255, 255, 255))
    textosnake = fonte.render("Snake", True, (255, 255, 255))
    textoseta = fonte.render("< ", True, (255, 255, 255))
    textoseta2 = fonte.render("> ", True, (255, 255, 255)) 
    setavol = fonte.render("< ", True, (255, 255, 255))
    setavol1 = fonte.render("> ", True, (255, 255, 255))
    
    # 2. Retângulos de colisão posicionados exatamente onde o texto vai ficar
    texto_rect = textoconfig.get_rect(topleft=(250, 70))
    config_rect = textosound.get_rect(topleft=(210, 260)) 
    snake_rect = textosnake.get_rect(topleft=(210, 320))  
    back_rect = textosetaback.get_rect(topleft=(5, 5)) 
    seta_rect = textoseta.get_rect(center=(350, 338))
    seta2_rect = textoseta2.get_rect(center=(400, 338))

    setavol_rect = setavol.get_rect(center=(350, 278))
    setavol1_rect = setavol1.get_rect(center=(400, 278))
    libera_dourado = [255, 215, 0]

    cores = [
        (0, 0, 255),      # 0: Azul
        (57, 255, 20),      # 1: claro
        (255, 69, 0)   # 2: Cinza claro
    ]
    cor_atual = 0
    vol_numerico = vol_numerico if vol_numerico is not None else 0.3
    config = True
    
    while config:
        fps.tick(60) # Mantém os 60 frames aqui no topo do loop
        
        # -------------------------------------------------------------
        # PARTE 1: LOOP DE EVENTOS (Apenas cliques únicos: Cor e Voltar)
        # -------------------------------------------------------------
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()

            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                # Voltar para o menu principal
                if back_rect.collidepoint(event.pos):
                    tocar_som()
                    config = False
                    menu_ativo = True
                
                # Seleção de cores nas setinhas (Clique único)
                elif seta_rect.collidepoint(event.pos):
                    tocar_som()
                    cor_atual = (cor_atual - 1) % len(cores)
                    
                    
            
                elif seta2_rect.collidepoint(event.pos):
                    tocar_som()
                    cor_atual = (cor_atual + 1) % len(cores)
                    
        # -------------------------------------------------------------
        # PARTE 2: DETECÇÃO DO MOUSE SEGURADO (Volume - Fora do for event!)
        # -------------------------------------------------------------
        mouse = pygame.mouse.get_pos()
        cliquesegurando = pygame.mouse.get_pressed()    
        
        # Puxa o número real do volume do mixer (Garante que nunca bugue)
        vol_numerico = pygame.mixer.music.get_volume()

        if cliquesegurando[0]: # Se o botão esquerdo estiver pressionado continuamente
            if setavol_rect.collidepoint(mouse):
                vol_numerico = max(0.0, vol_numerico - 0.01) # Reduz suavemente
                pygame.mixer.music.set_volume(vol_numerico)
                
               
            elif setavol1_rect.collidepoint(mouse):
                vol_numerico = min(1.0, vol_numerico + 0.01) # Aumenta suavemente
                pygame.mixer.music.set_volume(vol_numerico)
                
                

        # -------------------------------------------------------------
        # PARTE 3: FLUXO DE DESENHO DA TELA
        # -------------------------------------------------------------
        tela.fill((40, 40, 40))
        tela.blit(imagemmenu, (0, 0))
        
        # Desenha os textos principais
        tela.blit(textosetaback, back_rect)
        tela.blit(textoconfig, texto_rect)
        tela.blit(textosound, config_rect)
        tela.blit(textosnake, snake_rect)
        tela.blit(textoseta, seta_rect)
        tela.blit(textoseta2, seta2_rect)
        tela.blit(setavol, setavol_rect)
        tela.blit(setavol1, setavol1_rect)
        
        # CRIAÇÃO DA CHAVE DO TEXTO DO VOLUME (Usando nome diferente para não bugar a matemática)
        texto_volume = fontevol.render(f"{int(vol_numerico * 100)}%", True, (255, 255, 255))
        tela.blit(texto_volume, (setavol1_rect.x - 35, setavol1_rect.y + 6))
        
        # Desenha o quadrado indicador da cobra
        cor_selecionada = cores[cor_atual]
        pygame.draw.rect(tela, cor_selecionada, (seta_rect.x + 27, seta2_rect.y + 13, 15, 15))
        pygame.draw.rect(tela, (255, 255, 255), (seta_rect.x + 27, seta2_rect.y + 13, 15, 15), 1)

        # APENAS UM comando de atualizar no final do while todo!
        pygame.display.flip()
        # A ÚLTIMA LINHA DE TODAS dentro da def menu():
    return cor_atual, vol_numerico
  
       








