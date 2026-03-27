import pygame
from botoes import Button

# Função para desenhar a tela de todas as matérias
# Adiciona botões de compra de matéria e retorna lista de botões para interação

def desenhar_tela_materias(tela, fonte, fonte_status, jogador, materias_curso_atual, largura, altura, scroll_offset=0, voltar_callback=None):
    # Carregar e desenhar imagem de fundo se disponível
    try:
        imagem_fundo_materias_original = pygame.image.load("assets/materias_background.png")
        imagem_fundo_materias = pygame.transform.scale(imagem_fundo_materias_original, (largura, altura))
        tela.blit(imagem_fundo_materias, (0, 0))
    except Exception:
        tela.fill((30, 30, 60))

    # Adiciona overlay escuro translúcido para melhor leitura
    overlay = pygame.Surface((largura, altura), pygame.SRCALPHA)
    overlay.fill((20, 20, 40, 180))  # RGBA, alpha 180/255
    tela.blit(overlay, (0, 0))

    titulo = fonte.render("Todas as Matérias", True, (255, 255, 255))
    tela.blit(titulo, (largura//2 - titulo.get_width()//2, 30))

    # --- Cálculo da altura total do conteúdo para limitar o scroll ---
    total_height = 0
    for semestre in sorted(materias_curso_atual.keys()):
        total_height += 32  # Título do semestre
        materias = materias_curso_atual[semestre]
        total_height += len(materias) * 28  # Cada matéria
        total_height += 10  # Espaço extra entre semestres
    total_height += 90  # Espaço inicial (y=90)
    min_scroll = min(0, altura - total_height - 30)  # 30px de margem inferior

    # y inicial com scroll
    y = 90 + scroll_offset

    botoes_materias = []
    for semestre in sorted(materias_curso_atual.keys()):
        materias = materias_curso_atual[semestre]
        texto_sem = fonte.render(f"Semestre {semestre}", True, (200, 200, 255))
        tela.blit(texto_sem, (60, y))
        y += 32
        for materia in materias:
            status = ""
            cor = (180, 180, 180)
            pode_comprar = False
            # Só permite comprar se for semestre liberado e não concluída
            if semestre > jogador.semestre_atual:
                status = "(Bloqueada)"
                cor = (120, 120, 120)
            elif materia["nome"] in jogador.materias_concluidas.get(semestre, set()):
                status = "(Concluída)"
                cor = (100, 200, 100)
            elif semestre == jogador.semestre_atual:
                status = "(Disponível)"
                cor = (200, 200, 100)
                pode_comprar = True
            else:
                status = "(Aguardando semestre)"
                cor = (180, 180, 180)
            texto_mat = fonte_status.render(f"{materia['nome']} - {materia['kp']} KP {status}", True, cor)
            tela.blit(texto_mat, (90, y))
            # Botão de comprar matéria
            if pode_comprar:
                botao_compra = Button(
                    rect=(400, y, 100, 24),
                    color=(60, 120, 200),
                    text="Comprar",
                    font=fonte_status,
                    text_color=(255,255,255)
                )
                botao_compra.draw(tela)
                botoes_materias.append((botao_compra, semestre, materia))
            y += 28
        y += 10

    # Botão Voltar
    botao_voltar = Button(
        rect=(largura - 160, altura - 60, 130, 40),
        color=(80, 80, 180),
        text="Voltar",
        font=fonte,
        text_color=(255,255,255)
    )
    botao_voltar.draw(tela)
    # Retorna também o limite de scroll para uso externo
    return botao_voltar, botoes_materias, min_scroll, total_height

def tratar_eventos_materias(evento, mouse_pos, botao_voltar_materias, botoes_materias, jogador_atual):
    resultado = {}
    if botao_voltar_materias and botao_voltar_materias.is_clicked(evento):
        resultado['voltar'] = True
    for botao, semestre, materia in botoes_materias:
        botao.update_hover(mouse_pos)
        if botao.is_clicked(evento):
            if jogador_atual.comprar_materia(semestre, materia):
                resultado['materia_msg'] = f"Matéria '{materia['nome']}' concluída!"
            else:
                if materia["nome"] in jogador_atual.materias_concluidas.get(semestre, set()):
                    resultado['materia_msg'] = f"Matéria '{materia['nome']}' já concluída."
                else:
                    resultado['materia_msg'] = f"Precisa de {materia['kp']} KP para concluir '{materia['nome']}'!"
    return resultado

def tela_materias(tela, fonte_botao, fonte_status_materias, jogador_atual, materias_curso_atual, LARGURA_TELA, ALTURA_TELA, scroll_offset=0):
    # Fundo
    try:
        import pygame
        import os
        bg_path = os.path.join('assets', 'materias_background.png')
        if hasattr(pygame, 'image') and hasattr(pygame.image, 'load'):
            imagem_fundo = pygame.image.load(bg_path)
            imagem_fundo = pygame.transform.scale(imagem_fundo, (LARGURA_TELA, ALTURA_TELA))
            tela.blit(imagem_fundo, (0, 0))
    except Exception:
        tela.fill((220, 220, 240))
    # Título
    texto_titulo = fonte_botao.render('Matérias do Curso', True, (30,30,80))
    tela.blit(texto_titulo, (LARGURA_TELA//2 - texto_titulo.get_width()//2, 30))
    # Botão Voltar
    from botoes import Button
    botao_voltar = Button(rect=(30, 30, 120, 50), color=(80,80,80), text='Voltar', font=fonte_status_materias, text_color=(255,255,255))
    botao_voltar.draw(tela)
    # Listagem das matérias
    botoes_materias = []
    y_base = 120 + scroll_offset
    min_scroll = 0
    for semestre in sorted(materias_curso_atual.keys()):
        materias = materias_curso_atual[semestre]
        texto_semestre = fonte_status_materias.render(f"Semestre {semestre}", True, (40,40,120))
        tela.blit(texto_semestre, (60, y_base))
        y_base += 36
        for materia in materias:
            concluida = materia['nome'] in jogador_atual.materias_concluidas.get(semestre, set())
            cor = (60,180,60) if concluida else (60,60,180)
            botao = Button(rect=(80, y_base, 400, 36), color=cor, text=materia['nome'], font=fonte_status_materias, text_color=(255,255,255))
            botao.draw(tela)
            botoes_materias.append((botao, semestre, materia))
            y_base += 44
        y_base += 10
    min_scroll = min(0, ALTURA_TELA - y_base - 40)
    return botao_voltar, botoes_materias, min_scroll, None
