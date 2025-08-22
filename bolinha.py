# bolinha.py
import pygame
from config import *
# MUDANÇA: Não precisa mais importar as armas individuais aqui
from armas import Espada, Lanca, Adaga, Foice

class Bolinha:
    # --- MUDANÇA: O construtor agora recebe 'imagens_das_armas' ---
    def __init__(self, x, y, cor_bolinha, cor_arma, nome, tipo_arma, imagens_das_armas):
        self.pos = pygame.math.Vector2(x, y)
        self.raio = RAIO_BOLINHA
        self.cor = cor_bolinha
        self.nome = nome
        self.vida_maxima = 100
        self.vida_atual = 100
        self.velocidade = pygame.math.Vector2(random.uniform(-2 * FATOR_ESCALA, 2 * FATOR_ESCALA), random.uniform(-2 * FATOR_ESCALA, 2 * FATOR_ESCALA))
        self.aceleracao = pygame.math.Vector2(0, GRAVIDADE)
        self.elasticidade = ELASTICIDADE
        mapa_armas = {"espada": Espada, "lança": Lanca, "adaga": Adaga, "foice": Foice}
        # --- MUDANÇA: Passa o dicionário de imagens ao criar a arma ---
        self.arma = mapa_armas[tipo_arma](self, cor_arma, imagens_das_armas)
        self.imune_a_dano = False
        self.tempo_imune = 0
        self.DURACAO_IMUNIDADE = 0.5 * FPS
        self.envenenado = False
        self.ticks_restantes_veneno = 0
        self.contador_tick_veneno = 0

    def update(self, fator_tempo):
        self.mover(fator_tempo)
        self.verificar_colisao_parede()
        if self.imune_a_dano:
            self.tempo_imune -= 1 * fator_tempo
            if self.tempo_imune <= 0: self.imune_a_dano = False
        if self.envenenado: self.logica_veneno(fator_tempo)
        self.arma.update(fator_tempo)

    def mover(self, fator_tempo):
        self.velocidade += self.aceleracao * fator_tempo
        speed = self.velocidade.magnitude()
        if speed < VELOCIDADE_MINIMA and speed > 0:
            impulso = pygame.math.Vector2(random.uniform(-1, 1), random.uniform(-0.6, 0.6)).normalize()
            self.velocidade += impulso * IMPULSO_MINIMO * fator_tempo
        speed = self.velocidade.magnitude()
        if speed > VELOCIDADE_MAXIMA:
            self.velocidade = self.velocidade.normalize() * VELOCIDADE_MAXIMA
        self.pos += self.velocidade * fator_tempo

    def verificar_colisao_parede(self):
        if self.pos.x + self.raio > LARGURA: self.pos.x = LARGURA - self.raio; self.velocidade.x *= -self.elasticidade
        elif self.pos.x - self.raio < 0: self.pos.x = self.raio; self.velocidade.x *= -self.elasticidade
        if self.pos.y + self.raio > ALTURA:
            self.pos.y = ALTURA - self.raio; self.velocidade.y *= -self.elasticidade
            self.velocidade.x += random.uniform(-IMPULSO_HORIZONTAL_NO_QUIQUE, IMPULSO_HORIZONTAL_NO_QUIQUE)
        elif self.pos.y - self.raio < 0:
            self.pos.y = self.raio; self.velocidade.y *= -self.elasticidade
            self.velocidade.x += random.uniform(-IMPULSO_HORIZONTAL_NO_QUIQUE, IMPULSO_HORIZONTAL_NO_QUIQUE)

    def aplicar_knockback(self, pos_impacto):
        direcao_knockback = self.pos - pos_impacto
        if direcao_knockback.magnitude() > 0:
            vetor_knockback = direcao_knockback.normalize()
            self.velocidade += vetor_knockback * FORCA_KNOCKBACK
            self.velocidade *= FATOR_DAMPENING

    def logica_veneno(self, fator_tempo):
        self.contador_tick_veneno += 1 * fator_tempo
        if self.contador_tick_veneno >= FPS:
            self.contador_tick_veneno = 0
            self.sofrer_dano(1, ignora_imunidade=True)
            self.ticks_restantes_veneno -= 1
            if self.ticks_restantes_veneno <= 0: self.envenenado = False
    
    def parry(self):
        self.arma.parry()

    def sofrer_dano(self, quantidade, ignora_imunidade=False):
        if self.imune_a_dano and not ignora_imunidade: return
        self.vida_atual = max(0, self.vida_atual - quantidade)
        if not ignora_imunidade:
            self.imune_a_dano = True
            self.tempo_imune = self.DURACAO_IMUNIDADE
            
    def aplicar_veneno(self, limite_dano):
        self.envenenado = True
        self.ticks_restantes_veneno = limite_dano
        self.contador_tick_veneno = 0

    def draw(self, tela):
        cor_atual = AMARELO_VENENO if self.envenenado else self.cor
        pygame.draw.circle(tela, cor_atual, self.pos, self.raio)
        self.arma.draw(tela) # Agora vai chamar o novo método de desenhar com a imagem
        texto_vida = FONTE_VIDA_BOLA.render(str(int(self.vida_atual)), True, BRANCO)
        rect_texto = texto_vida.get_rect(center=self.pos)
        tela.blit(texto_vida, rect_texto)