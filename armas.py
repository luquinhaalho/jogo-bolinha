# armas.py

import pygame
# Importa todas as nossas constantes do arquivo de configuração
from config import *

class Arma:
    def __init__(self, bolinha_pai, cor, raio_orbita, dano_inicial):
        self.bolinha_pai = bolinha_pai; self.nome = "Arma Genérica"; self.cor = cor
        self.raio_orbita = raio_orbita; self.raio_arma = RAIO_ARMA; self.angulo = 0
        self.velocidade_rotacao = 4; self.pos = pygame.math.Vector2(0, 0)
        self.dano = dano_inicial; self.esta_parada = False; self.tempo_parado = 0
        self.DURACAO_PARADO = 0.5 * FPS; self.update(1.0)
    def update(self, fator_tempo):
        if self.esta_parada:
            self.tempo_parado -= 1 * fator_tempo
            if self.tempo_parado <= 0: self.esta_parada = False
        else: self.angulo = (self.angulo + self.velocidade_rotacao * fator_tempo) % 360
        angulo_radianos = math.radians(self.angulo)
        self.pos.x = self.bolinha_pai.pos.x + self.raio_orbita * math.cos(angulo_radianos)
        self.pos.y = self.bolinha_pai.pos.y + self.raio_orbita * math.sin(angulo_radianos)
    def reverter_rotacao(self): self.velocidade_rotacao *= -1
    def parry(self):
        if not self.esta_parada: self.esta_parada = True; self.tempo_parado = self.DURACAO_PARADO; self.reverter_rotacao()
    def draw(self, tela):
        pygame.draw.line(tela, self.cor, self.bolinha_pai.pos, self.pos, GROSSURA_ARMA)
        pygame.draw.circle(tela, self.cor, self.pos, self.raio_arma)
    def aplicar_efeito_acerto(self, inimigo): pass

class Espada(Arma):
    def __init__(self, bolinha_pai, cor): super().__init__(bolinha_pai, cor, RAIO_MEDIO, 1); self.nome = "Espada"
    def aplicar_efeito_acerto(self, inimigo): self.dano += 1
class Lanca(Arma):
    def __init__(self, bolinha_pai, cor): super().__init__(bolinha_pai, cor, RAIO_MEDIO, 1); self.nome = "Lança"
    def aplicar_efeito_acerto(self, inimigo): self.dano += 0.5; self.raio_orbita += 5 * FATOR_ESCALA
class Adaga(Arma):
    def __init__(self, bolinha_pai, cor): super().__init__(bolinha_pai, cor, RAIO_CURTO, 1); self.nome = "Adaga"
    def aplicar_efeito_acerto(self, inimigo):
        if self.velocidade_rotacao > 0: self.velocidade_rotacao += 2
        else: self.velocidade_rotacao -= 2
class Foice(Arma):
    def __init__(self, bolinha_pai, cor): super().__init__(bolinha_pai, cor, RAIO_MEDIO, 1); self.nome = "Foice"; self.limite_veneno = 1
    def aplicar_efeito_acerto(self, inimigo): inimigo.aplicar_veneno(self.limite_veneno); self.limite_veneno += 1