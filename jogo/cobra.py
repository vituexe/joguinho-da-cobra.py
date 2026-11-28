import pygame


TAMANHO_CELULA = 20
ARENA_ESQUERDA = 10
ARENA_DIREITA = 620
ARENA_TOPO = 60
ARENA_BASE = 460

class Cobra:
    def __init__(self, x, y, sx, sy, cor,pontos,corpo=None):
        self.x = x
        self.y = y
        self.sx = sx
        self.sy = sy
        self.cor = cor
        self.pontoo = pontos
        self.corpo = corpo if corpo is not None else []
        self.trava = False      

    def desenhar(self, tela):
        for parte in self.corpo:
            pygame.draw.rect(tela, self.cor, (parte[0], parte[1], 20, 20))
        pygame.draw.rect(tela, self.cor, (self.x, self.y, 20, 20))

    def controle(self, event):
        if event.type == pygame.KEYDOWN and not self.trava:
            if event.key == pygame.K_UP and self.sy != 20:
                self.sx = 0
                self.sy = -20
                self.trava = True
            elif event.key == pygame.K_DOWN and self.sy != -20:
                self.sx = 0
                self.sy = 20
                self.trava = True
            elif event.key == pygame.K_LEFT and self.sx != 20:
                self.sx = -20
                self.sy = 0
                self.trava = True
            elif event.key == pygame.K_RIGHT and self.sx != -20:
                self.sx = 20
                self.sy = 0
                self.trava = True

                
    def resetar(self):
        self.x = 320
        self.y = 240
        self.sx = 0
        self.sy = 20
        self.corpo = []
        
    def update(self):
        if self.corpo:
            self.corpo.insert(0, (self.x, self.y))
            self.corpo.pop()
        self.x += self.sx
        self.y += self.sy
        self.trava = False

    def borda(self, horizontal, vertical):
        if (self.x < ARENA_ESQUERDA or self.x >= ARENA_DIREITA
            or self.y < ARENA_TOPO or self.y >= ARENA_BASE):
                return True 
        
        return False


      
    def colisão(self, maca):
        cobra_rect = pygame.Rect(self.x, self.y, 20, 20)
        maca_rect = pygame.Rect(maca.x, maca.y, 20, 20)
        return cobra_rect.colliderect(maca_rect)

    def crescer(self):
        if self.corpo:
            self.corpo.append(self.corpo[-1])
        else:
            self.corpo.append((self.x, self.y))

    def colisão_corpo(self,cobra1,maca1):
        return cobra1.colisão(maca1)

    
        

    def colisão_propria(self):
       
        cabeca_rect = pygame.Rect(self.x, self.y, 20, 20)

        for parte in self.corpo[1:]:
            
            parte_rect = pygame.Rect(parte[0], parte[1], 20, 20)

            if cabeca_rect.colliderect(parte_rect):
                return True
                
        # CORREÇÃO 2: Se passou pelo loop e não bateu, retorna False
        return False
        
