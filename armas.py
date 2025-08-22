# armas.py
import pygame
from config import *

class Arma:
    def __init__(self, bolinha_pai, cor, raio_orbita, dano_inicial, imagens_das_armas):
        self.bolinha_pai = bolinha_pai
        self.nome = "Arma Genérica"
        self.cor = cor
        self.raio_orbita = raio_orbita
        self.raio_arma = RAIO_ARMA  # Hitbox circular
        self.angulo = 0
        self.velocidade_rotacao = 4
        self.pos = pygame.math.Vector2(0, 0) # Posição da HITBOX e do PIVOT da rotação
        self.dano = dano_inicial
        self.esta_parada = False
        self.tempo_parado = 0
        self.DURACAO_PARADO = 0.5 * FPS
        
        nome_chave = 'lança' if self.__class__.__name__ == 'Lanca' else self.__class__.__name__.lower()
        self.imagem_original = imagens_das_armas.get(nome_chave)
        
        self.update(1.0)

    def update(self, fator_tempo):
        if self.esta_parada:
            self.tempo_parado -= 1 * fator_tempo
            if self.tempo_parado <= 0: self.esta_parada = False
        else:
            self.angulo = (self.angulo + self.velocidade_rotacao * fator_tempo) % 360
        
        angulo_radianos = math.radians(self.angulo)
        self.pos.x = self.bolinha_pai.pos.x + self.raio_orbita * math.cos(angulo_radianos)
        self.pos.y = self.bolinha_pai.pos.y + self.raio_orbita * math.sin(angulo_radianos)

    def reverter_rotacao(self):
        self.velocidade_rotacao *= -1

    def parry(self):
        if not self.esta_parada:
            self.esta_parada = True
            self.tempo_parado = self.DURACAO_PARADO
            self.reverter_rotacao()

    def draw(self, tela):
        if not self.imagem_original:
            return

        # Lógica de rotação que centraliza a imagem no ponto de órbita
        imagem_rotacionada = pygame.transform.rotate(self.imagem_original, -self.angulo)
        rect_final = imagem_rotacionada.get_rect(center = self.pos)
        tela.blit(imagem_rotacionada, rect_final)
        
    def aplicar_efeito_acerto(self, inimigo):
        pass

# As classes filhas (Espada, Lanca, etc.)
class Espada(Arma):
    def __init__(self, bolinha_pai, cor, imagens_das_armas):
        super().__init__(bolinha_pai, cor, RAIO_MEDIO, 1, imagens_das_armas)
        self.nome = "Espada"
    def aplicar_efeito_acerto(self, inimigo):
        self.dano += 1

class Lanca(Arma):
    def __init__(self, bolinha_pai, cor, imagens_das_armas):
        super().__init__(bolinha_pai, cor, RAIO_MEDIO, 1, imagens_das_armas)
        self.nome = "Lança"
    def aplicar_efeito_acerto(self, inimigo):
        self.dano += 0.5
        self.raio_orbita += 5 * FATOR_ESCALA

class Adaga(Arma):
    def __init__(self, bolinha_pai, cor, imagens_das_armas):
        super().__init__(bolinha_pai, cor, RAIO_CURTO, 1, imagens_das_armas)
        self.nome = "Adaga"
    def aplicar_efeito_acerto(self, inimigo):
        if self.velocidade_rotacao > 0: self.velocidade_rotacao += 2
        else: self.velocidade_rotacao -= 2

class Foice(Arma):
    def __init__(self, bolinha_pai, cor, imagens_das_armas):
        super().__init__(bolinha_pai, cor, RAIO_MEDIO, 1, imagens_das_armas)
        self.nome = "Foice"
        self.limite_veneno = 1
    def aplicar_efeito_acerto(self, inimigo):
        inimigo.aplicar_veneno(self.limite_veneno)
        self.limite_veneno += 1