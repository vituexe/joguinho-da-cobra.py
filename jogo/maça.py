import pygame
import random
from cobra import (
    ARENA_BASE,
    ARENA_DIREITA,
    ARENA_ESQUERDA,
    ARENA_TOPO,
    TAMANHO_CELULA,
)

class Maça:
    def __init__(self, x, y, cor):
        self.x = x
        self.y = y
        self.cor = cor

    def desenhar(self, tela):
        pygame.draw.rect(tela, self.cor, (self.x, self.y, 20, 20))

    def reposicionar(self, horizontal, vertical, cobra, random):
        while True:
            self.x = random.randint(
                ARENA_ESQUERDA + 30// TAMANHO_CELULA,
                (ARENA_DIREITA - TAMANHO_CELULA) // TAMANHO_CELULA,
            ) * TAMANHO_CELULA
            self.y = random.randint(
                ARENA_TOPO // TAMANHO_CELULA,
                (ARENA_BASE -TAMANHO_CELULA )// TAMANHO_CELULA,
            ) * TAMANHO_CELULA

            # Verifica se a nova posição da maçã colide com a cobra
            if not any(part[0] == self.x and part[1] == self.y for part in cobra.corpo) and not (self.x == cobra.x and self.y == cobra.y):
                break

    def reseta (self):
        self.x = 320
        self.y = 240
        
    