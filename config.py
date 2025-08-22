# config.py
import pygame
import math
import random

# Inicialização do Pygame e da fonte
pygame.init()
pygame.font.init()


# Configurações da tela e jogo
LARGURA, ALTURA = 1280, 900
FATOR_ESCALA = (LARGURA + ALTURA) / 1100  # Fator para escalar valores com base na resolução
FPS = 60

# Cores
PRETO = (0, 0, 0); BRANCO = (255, 255, 255); VERMELHO = (200, 50, 50)
AZUL_CLARO = (100, 100, 255); VERDE_CLARO = (100, 255, 100); ROXO = (200, 0, 200)
AMARELO_ARMA_P1 = (255, 255, 0); CYAN_ARMA_P2 = (0, 255, 255); AMARELO_VENENO = (230, 255, 50)

# Fontes
FONTE_PADRAO = pygame.font.SysFont('Arial', int(30 * FATOR_ESCALA))
FONTE_MENU = pygame.font.SysFont('Arial Black', int(50 * FATOR_ESCALA))
FONTE_VIDA_BOLA = pygame.font.SysFont('Arial Black', int(22 * FATOR_ESCALA))

# Constantes da Bolinha
RAIO_BOLINHA = 30 * FATOR_ESCALA
VELOCIDADE_MAXIMA = 8 * FATOR_ESCALA
VELOCIDADE_MINIMA = 2 * FATOR_ESCALA
IMPULSO_MINIMO = 1.5 * FATOR_ESCALA
GRAVIDADE = 0.08 * FATOR_ESCALA
ELASTICIDADE = 2
FORCA_KNOCKBACK = 12 * FATOR_ESCALA
FATOR_DAMPENING = 0.85
IMPULSO_HORIZONTAL_NO_QUIQUE = 1 * FATOR_ESCALA

# Constantes da Arma
RAIO_ARMA = 15 * FATOR_ESCALA
GROSSURA_ARMA = int(8 * FATOR_ESCALA)
RAIO_CURTO = RAIO_BOLINHA 
RAIO_MEDIO = RAIO_BOLINHA

# Tamanho original da arte em pixels.
TAMANHO_ARTE_ORIGINAL = 32 

# Fator de escala para cada arma (quanto maior o número, maior a arma).
# Sinta-se à vontade para ajustar estes valores!
FATOR_ESCALA_ESPADA = 4.6
FATOR_ESCALA_LANCA = 7.6
FATOR_ESCALA_ADAGA = 4.0
FATOR_ESCALA_FOICE = 5.0

# Calcula o tamanho final de forma proporcional (sempre um quadrado, sem distorção).
TAMANHO_ESPADA = (int(TAMANHO_ARTE_ORIGINAL * FATOR_ESCALA_ESPADA), int(TAMANHO_ARTE_ORIGINAL * FATOR_ESCALA_ESPADA))
TAMANHO_LANCA = (int(TAMANHO_ARTE_ORIGINAL * FATOR_ESCALA_LANCA), int(TAMANHO_ARTE_ORIGINAL * FATOR_ESCALA_LANCA))
TAMANHO_ADAGA = (int(TAMANHO_ARTE_ORIGINAL * FATOR_ESCALA_ADAGA), int(TAMANHO_ARTE_ORIGINAL * FATOR_ESCALA_ADAGA))
TAMANHO_FOICE = (int(TAMANHO_ARTE_ORIGINAL * FATOR_ESCALA_FOICE), int(TAMANHO_ARTE_ORIGINAL * FATOR_ESCALA_FOICE))


# Efeitos
DURACAO_SLOW_MOTION = 0.25 * FPS
FATOR_SLOW_MOTION = 0.2