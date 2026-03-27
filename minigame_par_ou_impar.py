import pygame
import random
from botoes import Button

def minigame_par_ou_impar(tela, fonte, fonte_pequena, largura, altura, pontos_disponiveis):
    escolha_jogador = None  # 0=Par, 1=Ímpar
    valor_aposta = 0
    input_aposta = ''
    resultado = None
    feedback = ''
    clock = pygame.time.Clock()
    
    while True:
        tela.fill((30,30,60))
        # Caixa central
        box_w, box_h = 420, 340
        x_box = (largura - box_w)//2
        y_box = (altura - box_h)//2
        pygame.draw.rect(tela, (240,240,255), (x_box, y_box, box_w, box_h), border_radius=18)
        pygame.draw.rect(tela, (80,80,200), (x_box, y_box, box_w, box_h), 4, border_radius=18)
        
        # Título
        texto_titulo = fonte.render('Par ou Ímpar', True, (30,30,80))
        tela.blit(texto_titulo, (x_box+box_w//2 - texto_titulo.get_width()//2, y_box+20))
        
        # Escolha Par/Ímpar
        texto_escolha = fonte_pequena.render('Escolha:', True, (30,30,80))
        tela.blit(texto_escolha, (x_box+40, y_box+70))
        rect_par = pygame.Rect(x_box+40, y_box+110, 120, 50)
        rect_impar = pygame.Rect(x_box+box_w-160, y_box+110, 120, 50)
        cor_par = (80,180,80) if escolha_jogador == 0 else (60,60,180)
        cor_impar = (80,180,80) if escolha_jogador == 1 else (60,60,180)
        pygame.draw.rect(tela, cor_par, rect_par, border_radius=10)
        pygame.draw.rect(tela, cor_impar, rect_impar, border_radius=10)
        tela.blit(fonte_pequena.render('Par', True, (255,255,255)), (rect_par.x+30, rect_par.y+10))
        tela.blit(fonte_pequena.render('Ímpar', True, (255,255,255)), (rect_impar.x+20, rect_impar.y+10))
        
        # Input de aposta
        texto_aposta = fonte_pequena.render(f'Aposte seus pontos (KP):', True, (30,30,80))
        tela.blit(texto_aposta, (x_box+40, y_box+180))
        rect_input = pygame.Rect(x_box+40, y_box+220, 120, 40)
        pygame.draw.rect(tela, (255,255,255), rect_input, border_radius=8)
        pygame.draw.rect(tela, (80,80,200), rect_input, 2, border_radius=8)
        texto_input = fonte_pequena.render(input_aposta, True, (30,30,80))
        tela.blit(texto_input, (rect_input.x+10, rect_input.y+8))
        tela.blit(fonte_pequena.render(f'Disponível: {pontos_disponiveis} KP', True, (60,60,60)), (x_box+180, y_box+230))
        
        # Botão Jogar
        rect_jogar = pygame.Rect(x_box+box_w//2-60, y_box+280, 120, 40)
        cor_jogar = (80,180,80) if escolha_jogador is not None and input_aposta.isdigit() and 0 < int(input_aposta) <= pontos_disponiveis else (180,180,180)
        pygame.draw.rect(tela, cor_jogar, rect_jogar, border_radius=10)
        tela.blit(fonte_pequena.render('Jogar', True, (255,255,255)), (rect_jogar.x+30, rect_jogar.y+8))
        # Botão Voltar (na mesma linha do Jogar)
        rect_voltar = pygame.Rect(x_box+40, y_box+280, 100, 40)
        pygame.draw.rect(tela, (80,80,80), rect_voltar, border_radius=10)
        tela.blit(fonte_pequena.render('Voltar', True, (255,255,255)), (rect_voltar.x+18, rect_voltar.y+8))
        
        # Feedback
        if feedback:
            tela.blit(fonte_pequena.render(feedback, True, (200,80,80)), (x_box+40, y_box+box_h-40))
        
        pygame.display.flip()
        if resultado is not None:
            esperando_interacao = True
            while esperando_interacao:
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        pygame.quit()
                        exit()
                    if event.type == pygame.MOUSEBUTTONDOWN or event.type == pygame.KEYDOWN:
                        return resultado
            # nunca chega aqui, pois retorna
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
            # Botão Voltar deve funcionar sempre, mesmo após resultado
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if rect_voltar.collidepoint(event.pos):
                    print("VOLTAR CLICADO")
                    return 'voltar'
                if resultado is None:
                    if rect_par.collidepoint(event.pos):
                        escolha_jogador = 0
                    elif rect_impar.collidepoint(event.pos):
                        escolha_jogador = 1
                    elif rect_jogar.collidepoint(event.pos):
                        if escolha_jogador is not None and input_aposta.isdigit() and 0 < int(input_aposta) <= pontos_disponiveis:
                            valor_aposta = int(input_aposta)
                            num_jogador = random.randint(0,5)
                            num_cpu = random.randint(0,5)
                            soma = num_jogador + num_cpu
                            par_ou_impar = soma % 2
                            if par_ou_impar == escolha_jogador:
                                resultado = ('ganhou', valor_aposta, valor_aposta)
                                feedback = f'Você: {num_jogador} | CPU: {num_cpu} | Soma: {soma} | Você ganhou {valor_aposta} KP!'
                            else:
                                resultado = ('perdeu', valor_aposta, -valor_aposta)
                                feedback = f'Você: {num_jogador} | CPU: {num_cpu} | Soma: {soma} | Você perdeu {valor_aposta} KP.'
            if event.type == pygame.KEYDOWN:
                if resultado is None:
                    if event.key == pygame.K_BACKSPACE:
                        input_aposta = input_aposta[:-1]
                    elif event.unicode.isdigit() and len(input_aposta) < 6:
                        input_aposta += event.unicode
    return None