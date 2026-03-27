import pygame

def tela_menu_jogos(tela, fonte_botao, fonte_upgrade, BRANCO, LARGURA_TELA, ALTURA_TELA):
    # Fundo escurecido
    overlay = pygame.Surface((LARGURA_TELA, ALTURA_TELA), pygame.SRCALPHA)
    overlay.fill((0,0,0,180))
    tela.blit(overlay, (0,0))
    # Caixa do menu de jogos
    largura_menu = 400
    altura_menu = 300
    x_menu = (LARGURA_TELA - largura_menu)//2
    y_menu = (ALTURA_TELA - altura_menu)//2
    pygame.draw.rect(tela, (240,240,255), (x_menu, y_menu, largura_menu, altura_menu), border_radius=16)
    pygame.draw.rect(tela, (80,80,200), (x_menu, y_menu, largura_menu, altura_menu), 4, border_radius=16)
    # Título
    texto_titulo = fonte_botao.render('Menu de Jogos', True, (30,30,80))
    tela.blit(texto_titulo, (x_menu+largura_menu//2 - texto_titulo.get_width()//2, y_menu+30))
    # Botão Par ou Ímpar
    rect_parimpar = pygame.Rect(x_menu+60, y_menu+100, 280, 50)
    pygame.draw.rect(tela, (200,120,0), rect_parimpar, border_radius=10)
    tela.blit(fonte_upgrade.render('Par ou Ímpar', True, BRANCO), (rect_parimpar.x+90, rect_parimpar.y+12))
    # Botão Pedra Papel Tesoura
    rect_ppt = pygame.Rect(x_menu+60, y_menu+160, 280, 50)
    pygame.draw.rect(tela, (0,150,200), rect_ppt, border_radius=10)
    tela.blit(fonte_upgrade.render('Pedra Papel Tesoura', True, BRANCO), (rect_ppt.x+60, rect_ppt.y+12))
    # Botão Voltar
    rect_voltar = pygame.Rect(x_menu+60, y_menu+220, 280, 50)
    pygame.draw.rect(tela, (80,80,80), rect_voltar, border_radius=10)
    tela.blit(fonte_upgrade.render('Voltar', True, BRANCO), (rect_voltar.x+120, rect_voltar.y+12))
    # Retorna as áreas dos botões para uso externo
    return {'rect_parimpar': rect_parimpar, 'rect_ppt': rect_ppt, 'rect_voltar': rect_voltar}

def tratar_eventos_menu_jogos(evento, mouse_pos, rects):
    """
    Recebe o evento, mouse_pos e os retângulos dos botões.
    Retorna o novo estado ou ação selecionada.
    """
    if evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
        print(f"DEBUG: Mouse click at {mouse_pos}")
        if rects['rect_parimpar'].collidepoint(mouse_pos):
            print("DEBUG: Par ou Ímpar button clicked")
            return 'minigame_par_ou_impar'
        elif rects['rect_ppt'].collidepoint(mouse_pos):
            print("DEBUG: Pedra Papel Tesoura button clicked")
            return 'minigame_pedra_papel_tesoura'
        elif rects['rect_voltar'].collidepoint(mouse_pos):
            print("DEBUG: Voltar button clicked")
            return 'voltar'
    return None
