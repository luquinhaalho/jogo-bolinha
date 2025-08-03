# main.py

import pygame
# Importa as constantes e a classe Bolinha
from config import *
from bolinha import Bolinha

# --- MUDANÇA: A função agora recebe a tela onde vai desenhar ---
def desenhar_texto(tela, texto, fonte, cor, x, y):
    obj_texto = fonte.render(texto, True, cor)
    rect_texto = obj_texto.get_rect(center=(x, y))
    tela.blit(obj_texto, rect_texto)

# --- MUDANÇA: A função agora recebe a tela para o menu ---
def menu_selecao(tela):
    escolhas = {"P1": None, "P2": None}
    jogador_atual = "P1"
    mapa_teclas_armas = { pygame.K_1: "espada", pygame.K_2: "lança", pygame.K_3: "adaga", pygame.K_4: "foice" }
    while True:
        # Usa a tela que foi passada como argumento
        tela.fill(PRETO)
        titulo = f"Jogador {jogador_atual[-1]}, escolha sua arma:"
        desenhar_texto(tela, titulo, FONTE_MENU, BRANCO, LARGURA/2, ALTURA * 0.1)
        desenhar_texto(tela, "1: Espada", FONTE_PADRAO, VERMELHO, LARGURA/2, ALTURA * 0.3)
        desenhar_texto(tela, "2: Lança", FONTE_PADRAO, AZUL_CLARO, LARGURA/2, ALTURA * 0.45)
        desenhar_texto(tela, "3: Adaga", FONTE_PADRAO, VERDE_CLARO, LARGURA/2, ALTURA * 0.6)
        desenhar_texto(tela, "4: Foice", FONTE_PADRAO, ROXO, LARGURA/2, ALTURA * 0.75)
        
        pygame.display.flip()
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
            if event.type == pygame.KEYDOWN and event.key in mapa_teclas_armas:
                escolha = mapa_teclas_armas[event.key]
                if jogador_atual == "P1":
                    escolhas["P1"] = escolha
                    jogador_atual = "P2"
                else:
                    escolhas["P2"] = escolha
                    return escolhas

def main():
    # --- MUDANÇA: A inicialização da tela e do relógio agora é feita aqui ---
    tela = pygame.display.set_mode((LARGURA, ALTURA))
    pygame.display.set_caption("Simulador de Batalha de Bolinhas")
    relogio = pygame.time.Clock()

    # Passa a tela criada para a função do menu
    escolhas = menu_selecao(tela)
    
    mapa_cores_bolinha = { "espada": VERMELHO, "lança": AZUL_CLARO, "adaga": VERDE_CLARO, "foice": ROXO }
    cor_bolinha1 = mapa_cores_bolinha[escolhas["P1"]]
    cor_bolinha2 = mapa_cores_bolinha[escolhas["P2"]]
    
    bolinha1 = Bolinha(LARGURA * 0.25, ALTURA / 2, cor_bolinha1, AMARELO_ARMA_P1, "Jogador 1", escolhas["P1"])
    bolinha2 = Bolinha(LARGURA * 0.75, ALTURA / 2, cor_bolinha2, CYAN_ARMA_P2, "Jogador 2", escolhas["P2"])
    
    slow_motion_ativo = False
    slow_motion_timer = 0
    vencedor = None
    rodando = True
    
    while rodando:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                rodando = False
        
        fator_tempo = 1.0
        if slow_motion_ativo:
            fator_tempo = FATOR_SLOW_MOTION
            slow_motion_timer -= 1
            if slow_motion_timer <= 0:
                slow_motion_ativo = False
        
        if not vencedor:
            bolinha1.update(fator_tempo)
            bolinha2.update(fator_tempo)
            
            # Lógica de colisões...
            dist_bolas = bolinha1.pos.distance_to(bolinha2.pos)
            if dist_bolas < bolinha1.raio + bolinha2.raio and dist_bolas > 0:
                overlap = (bolinha1.raio + bolinha2.raio) - dist_bolas
                vetor_colisao = (bolinha2.pos - bolinha1.pos).normalize()
                bolinha1.pos -= vetor_colisao * (overlap / 2)
                bolinha2.pos += vetor_colisao * (overlap / 2)
                bolinha1.velocidade, bolinha2.velocidade = bolinha2.velocidade, bolinha1.velocidade
            
            dist_parry = bolinha1.arma.pos.distance_to(bolinha2.arma.pos)
            if dist_parry < bolinha1.arma.raio_arma + bolinha2.arma.raio_arma:
                if not bolinha1.arma.esta_parada and not bolinha2.arma.esta_parada:
                    bolinha1.parry()
                    bolinha2.parry()
            
            dist_acerto1 = bolinha1.arma.pos.distance_to(bolinha2.pos)
            if dist_acerto1 < bolinha1.arma.raio_arma + bolinha2.raio:
                if not bolinha2.imune_a_dano:
                    bolinha2.sofrer_dano(bolinha1.arma.dano)
                    bolinha1.arma.aplicar_efeito_acerto(bolinha2)
                    bolinha2.aplicar_knockback(bolinha1.arma.pos)
                    slow_motion_ativo = True
                    slow_motion_timer = DURACAO_SLOW_MOTION
            
            dist_acerto2 = bolinha2.arma.pos.distance_to(bolinha1.pos)
            if dist_acerto2 < bolinha2.arma.raio_arma + bolinha1.raio:
                if not bolinha1.imune_a_dano:
                    bolinha1.sofrer_dano(bolinha2.arma.dano)
                    bolinha2.arma.aplicar_efeito_acerto(bolinha1)
                    bolinha1.aplicar_knockback(bolinha2.arma.pos)
                    slow_motion_ativo = True
                    slow_motion_timer = DURACAO_SLOW_MOTION
            
            if bolinha1.vida_atual <= 0:
                vencedor = bolinha2
            elif bolinha2.vida_atual <= 0:
                vencedor = bolinha1

        # Lógica de desenho
        tela.fill(PRETO)
        bolinha1.draw(tela)
        bolinha2.draw(tela)
        
        if vencedor:
            desenhar_texto(tela, f"VENCEDOR: {vencedor.nome}!", FONTE_MENU, (0, 200, 0), LARGURA/2, ALTURA/2)
        
        pygame.display.flip()
        relogio.tick(FPS)
    
    pygame.quit()

if __name__ == "__main__":
    main()  