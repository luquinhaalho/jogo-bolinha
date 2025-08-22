# assets.py
import pygame
import os
# Importa os tamanhos escalados de config.py
from config import TAMANHO_ESPADA, TAMANHO_LANCA, TAMANHO_ADAGA, TAMANHO_FOICE

# A função agora recebe o tamanho como argumento novamente
def _carregar_imagem_unica(nome_arquivo, tamanho):
    """Função auxiliar para carregar e redimensionar uma imagem."""
    caminho = os.path.join('assets', nome_arquivo)
    try:
        imagem = pygame.image.load(caminho).convert_alpha()
        imagem = pygame.transform.scale(imagem, tamanho)
        return imagem
    except pygame.error as e:
        print(f"Erro ao carregar a imagem {caminho}: {e}")
        return pygame.Surface(tamanho, pygame.SRCALPHA)

def carregar_recursos():
    """
    Carrega todas as imagens, passando o tamanho correto para cada uma.
    """
    recursos = {
        'espada': _carregar_imagem_unica('espada.png', TAMANHO_ESPADA),
        'lança': _carregar_imagem_unica('lanca.png', TAMANHO_LANCA),
        'adaga': _carregar_imagem_unica('adaga.png', TAMANHO_ADAGA),
        'foice': _carregar_imagem_unica('foice.png', TAMANHO_FOICE),
    }

    # --- APLICA A ROTAÇÃO INICIAL DE -45 GRAUS ---
    # Este loop passa por cada imagem carregada e aplica a rotação
    # que você pediu. A partir daqui, o resto do jogo já receberá
    # a imagem com a angulação correta.
    for nome_arma in recursos:
        recursos[nome_arma] = pygame.transform.rotate(recursos[nome_arma], -45)

    return recursos