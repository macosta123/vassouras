import pygame
import random
from botoes import Button

def minigame_ppt(tela, fonte, fonte_pequena, largura, altura, pontos_disponiveis):
    escolha_jogador = None  # 0=Pedra, 1=Papel, 2=Tesoura
    valor_aposta = 0
    input_aposta = ''
    resultado = None
    feedback = ''
    clock = pygame.time.Clock()
    opcoes = ['Pedra', 'Papel', 'Tesoura']
    while True:
        tela.fill((30,30,60))
        box_w, box_h = 420, 340
        x_box = (largura - box_w)//2
        y_box = (altura - box_h)//2
        pygame.draw.rect(tela, (240,240,255), (x_box, y_box, box_w, box_h), border_radius=18)
        pygame.draw.rect(tela, (80,80,200), (x_box, y_box, box_w, box_h), 4, border_radius=18)
        texto_titulo = fonte.render('Pedra, Papel ou Tesoura', True, (30,30,80))
        tela.blit(texto_titulo, (x_box+box_w//2 - texto_titulo.get_width()//2, y_box+20))
        texto_escolha = fonte_pequena.render('Escolha:', True, (30,30,80))
        tela.blit(texto_escolha, (x_box+40, y_box+70))
        rects = [pygame.Rect(x_box+40+i*120, y_box+110, 100, 50) for i in range(3)]
        for i, rect in enumerate(rects):
            cor = (80,180,80) if escolha_jogador == i else (60,60,180)
            pygame.draw.rect(tela, cor, rect, border_radius=10)
            tela.blit(fonte_pequena.render(opcoes[i], True, (255,255,255)), (rect.x+10, rect.y+10))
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
        # Botão Voltar (alinhado à esquerda na mesma linha do Jogar)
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
                    for i, rect in enumerate(rects):
                        if rect.collidepoint(event.pos):
                            escolha_jogador = i
                    if rect_jogar.collidepoint(event.pos):
                        if escolha_jogador is not None and input_aposta.isdigit() and 0 < int(input_aposta) <= pontos_disponiveis:
                            valor_aposta = int(input_aposta)
                            escolha_cpu = random.randint(0,2)
                            if escolha_jogador == escolha_cpu:
                                resultado = ('empate', valor_aposta, 0)
                                feedback = f'CPU escolheu {opcoes[escolha_cpu]}. Empate!'
                            elif (escolha_jogador == 0 and escolha_cpu == 2) or (escolha_jogador == 1 and escolha_cpu == 0) or (escolha_jogador == 2 and escolha_cpu == 1):
                                resultado = ('ganhou', valor_aposta, valor_aposta)
                                feedback = f'CPU escolheu {opcoes[escolha_cpu]}. Você ganhou {valor_aposta} KP!'
                            else:
                                resultado = ('perdeu', valor_aposta, -valor_aposta)
                                feedback = f'CPU escolheu {opcoes[escolha_cpu]}. Você perdeu {valor_aposta} KP.'
            if event.type == pygame.KEYDOWN:
                if resultado is None:
                    if event.key == pygame.K_BACKSPACE:
                        input_aposta = input_aposta[:-1]
                    elif event.unicode.isdigit() and len(input_aposta) < 6:
                        input_aposta += event.unicode
    return None