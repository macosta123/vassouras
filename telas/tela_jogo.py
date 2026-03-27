import pygame
from quiz import get_quizzes_by_course

def tela_jogo(
    tela, fontes, cores, jogador_atual, objetivo_semestres, imagem_fundo_jogo,
    botao_estudar, botao_todas_materias, botao_upgrade_livros, botao_gerador_grupo, botao_avancar_semestre,
    materia_msg, materia_msg_timer, mensagem_requisito, mensagem_requisito_timer,
    mensagem_evento, evento_ativo, EVENTO_FESTA, imagem_festa_full, evento_timer,
    box_eventos_rect, botao_evento_festa, botao_evento_quiz, botao_evento_jogos,
    LARGURA_TELA, ALTURA_TELA
):
    fonte = fontes['fonte']
    fonte_botao = fontes['fonte_botao']
    fonte_upgrade = fontes['fonte_upgrade']
    fonte_semestre_login = fontes['fonte_semestre_login']
    BRANCO = cores['BRANCO']

    if imagem_fundo_jogo:
        tela.blit(imagem_fundo_jogo, (0,0))
        overlay = pygame.Surface((LARGURA_TELA, ALTURA_TELA), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 80))
        tela.blit(overlay, (0, 0))
    else:
        tela.fill((210, 220, 240))

    if jogador_atual:
        # Mover o botão Estudar ainda mais para baixo
        botao_estudar.rect.centerx = LARGURA_TELA // 2
        botao_estudar.rect.centery = 480  # Valor ainda maior para descer mais
        botao_estudar.draw(tela)
        # Mensagem abaixo do botão Estudar
        texto_abaixo_estudar = fonte_upgrade.render("Dica: Estude sempre para progredir!", True, (180, 220, 255))
        pos_x = botao_estudar.rect.centerx - texto_abaixo_estudar.get_width() // 2
        pos_y = botao_estudar.rect.bottom + 12
        tela.blit(texto_abaixo_estudar, (pos_x, pos_y))
        # Fonte menor para pontuações
        fonte_pontos = pygame.font.Font(None, 24)
        # Renderizar informações do jogador e pontuações em coluna no topo
        x = 10
        y = 10
        texto_nome_hud = fonte_pontos.render(f"Estudante: {jogador_atual.nome} | Idade: {jogador_atual.idade} | Curso: {jogador_atual.curso}", True, BRANCO)
        tela.blit(texto_nome_hud, (x, y))
        y += texto_nome_hud.get_height() + 2
        # Exibir corretamente o progresso conforme o curso (período/semestre) IMEDIATAMENTE APÓS INFO DO JOGADOR
        total_periodos = 8
        if hasattr(jogador_atual, 'curso') and jogador_atual.curso:
            from config import MATERIAS_CURSOS
            materias_curso = MATERIAS_CURSOS.get(jogador_atual.curso, {})
            total_periodos = max(materias_curso.keys()) if materias_curso else 8
        texto_semestre_info = fonte_semestre_login.render(f"Período: {min(jogador_atual.semestre_atual, total_periodos)} / {total_periodos}", True, BRANCO)
        tela.blit(texto_semestre_info, (x, y))
        y += texto_semestre_info.get_height() + 2
        # Agora KP e pontuações vêm depois
        texto_kp = fonte_pontos.render(f"KP: {jogador_atual.get_kp_display()}", True, BRANCO)
        tela.blit(texto_kp, (x, y))
        y += texto_kp.get_height() + 2
        texto_kpc = fonte_pontos.render(f"KP por Clique: {jogador_atual.kp_por_clique}", True, BRANCO)
        tela.blit(texto_kpc, (x, y))
        y += texto_kpc.get_height() + 2
        texto_kps = fonte_pontos.render(f"KP por Segundo: {jogador_atual.get_kps_display()}", True, BRANCO)
        tela.blit(texto_kps, (x, y))
        # Botão menu de matérias
        botao_todas_materias.rect.topleft = (10, 150)
        botao_todas_materias.rect.size = (200, 60)
        botao_todas_materias.draw(tela)
        # Botão Avançar Semestre logo abaixo do botão de matérias
        botao_avancar_semestre.rect.topleft = (10, botao_todas_materias.rect.bottom + 10)
        botao_avancar_semestre.rect.size = (200, 60)
        botao_avancar_semestre.draw(tela)
        # Exibe o custo do semestre abaixo do botão
        if not jogador_atual.graduado:
            custo_display_semestre = jogador_atual.kp_para_proximo_semestre if jogador_atual.semestre_atual <= objetivo_semestres else 0
            texto_avancar2 = fonte_semestre_login.render(f"Custo: {custo_display_semestre} KP", True, BRANCO)
            texto_avancar2_rect = texto_avancar2.get_rect(center=(botao_avancar_semestre.rect.centerx, botao_avancar_semestre.rect.bottom + 15))
            tela.blit(texto_avancar2, texto_avancar2_rect)
        # Botão de upgrade "Livros Melhores"
        botao_upgrade_livros.draw(tela)
        # Botão de gerador "Grupo de Estudo"
        botao_gerador_grupo.draw(tela)
        # Botão "Avançar Semestre" ou Mensagem de Vitória
        if jogador_atual.graduado:
            texto_vitoria = fonte_botao.render("Parabéns, Graduado!", True, BRANCO)
            texto_vitoria_rect = texto_vitoria.get_rect(center=(LARGURA_TELA // 2, ALTURA_TELA // 2 + 150))
            tela.blit(texto_vitoria, texto_vitoria_rect)
        # Mensagem de conclusão de matéria temporizada
        if materia_msg:
            tempo_materia_msg = pygame.time.get_ticks() - materia_msg_timer if materia_msg_timer else 0
            if tempo_materia_msg < 3000:
                texto_materia_msg = fonte_upgrade.render(materia_msg, True, (255,255,0))
                tela.blit(texto_materia_msg, (LARGURA_TELA//2 - texto_materia_msg.get_width()//2, 170))
        # Mensagem de requisitos
        if mensagem_requisito:
            tempo_passado = pygame.time.get_ticks() - mensagem_requisito_timer if mensagem_requisito_timer else 0
            if tempo_passado < 2500:
                largura_msg = 600
                altura_msg = 60
                x_msg = (LARGURA_TELA - largura_msg) // 2
                y_msg = botao_avancar_semestre.rect.top - 80
                caixa_msg = pygame.Surface((largura_msg, altura_msg), pygame.SRCALPHA)
                caixa_msg.fill((40, 0, 0, 210))
                tela.blit(caixa_msg, (x_msg, y_msg))
                pygame.draw.rect(tela, (255, 80, 80), (x_msg, y_msg, largura_msg, altura_msg), 3, border_radius=12)
                texto_req = fonte_botao.render(mensagem_requisito, True, (255, 200, 200))
                texto_req_rect = texto_req.get_rect(center=(LARGURA_TELA//2, y_msg + altura_msg//2))
                tela.blit(texto_req, texto_req_rect)
        # Mensagem de evento ativo
        if mensagem_evento:
            if evento_ativo == EVENTO_FESTA and imagem_festa_full:
                tempo_festa = pygame.time.get_ticks() - evento_timer
                if tempo_festa < 3000:
                    tela.blit(imagem_festa_full, (0, 0))
                else:
                    y_msg = 240
                    texto_evento = fonte_botao.render(mensagem_evento, True, (255, 120, 0))
                    tela.blit(texto_evento, (LARGURA_TELA//2 - texto_evento.get_width()//2, y_msg))
            else:
                y_msg = 240
                texto_evento = fonte_botao.render(mensagem_evento, True, (255, 120, 0))
                tela.blit(texto_evento, (LARGURA_TELA//2 - texto_evento.get_width()//2, y_msg))
        # Box de eventos e botões de teste
        pygame.draw.rect(tela, (30,30,60), box_eventos_rect, border_radius=12)
        pygame.draw.rect(tela, (180,180,255), box_eventos_rect, 3, border_radius=12)
        texto_box = fonte_upgrade.render("Eventos", True, (220,220,255))
        tela.blit(texto_box, (box_eventos_rect.x + (box_eventos_rect.width-texto_box.get_width())//2, box_eventos_rect.y - 22))
        botao_evento_festa.draw(tela)
        botao_evento_quiz.draw(tela)
        botao_evento_jogos.draw(tela)
        # Botão Sair para o Lobby (agora no canto inferior esquerdo)
        botao_sair_lobby = None
        sair_lobby_rect = pygame.Rect(20, ALTURA_TELA - 70, 150, 50)
        botao_sair_lobby = botao_sair_lobby or __import__('botoes').Button(
            rect=(20, ALTURA_TELA - 70, 150, 50),
            color=(180, 60, 60),
            text="Sair para o Lobby",
            font=fonte_upgrade,
            text_color=(255,255,255)
        )
        botao_sair_lobby.draw(tela)

        return botao_sair_lobby

def tratar_eventos_jogo(
    evento, mouse_pos, jogador_atual, bloqueio_click,
    botao_estudar, botao_upgrade_livros, botao_gerador_grupo, botao_avancar_semestre,
    botao_todas_materias, botao_evento_festa, botao_evento_quiz, botao_evento_jogos,
    materias_curso_atual, REQUISITOS_SEMESTRE, objetivo_semestres,
    estado_atual, quiz_ativo, quiz_pergunta, QUIZZES, random,
    EVENTO_FESTA, EVENTO_QUIZ
):
    """
    Modulariza o tratamento de eventos da tela principal do jogo.
    Retorna um dicionário com possíveis mudanças de estado e variáveis.
    """
    resultado = {}
    if jogador_atual:
        if botao_estudar.is_clicked(evento) and not jogador_atual.graduado and not bloqueio_click:
            jogador_atual.clicar_estudar()
        elif botao_upgrade_livros.is_clicked(evento) and not jogador_atual.graduado:
            jogador_atual.comprar_upgrade_livros(50, 1)
        elif botao_gerador_grupo.is_clicked(evento) and not jogador_atual.graduado:
            jogador_atual.comprar_gerador_grupo(200, 1)
        # Avançar semestre
        if not jogador_atual.graduado:
            if botao_avancar_semestre.is_clicked(evento):
                req = REQUISITOS_SEMESTRE.get(jogador_atual.semestre_atual, {"kp": 0, "cliques": 0})
                materias = materias_curso_atual.get(jogador_atual.semestre_atual, [])
                concluidas = jogador_atual.materias_concluidas.get(jogador_atual.semestre_atual, set())
                todas_concluidas = all(m["nome"] in concluidas for m in materias)
                if jogador_atual.pontos_de_conhecimento >= req["kp"] and jogador_atual.cliques_estudar >= req["cliques"] and todas_concluidas:
                    resultado['avancar_semestre'] = True
                else:
                    faltam = [m["nome"] for m in materias if m["nome"] not in concluidas]
                    faltam_str = ", ".join(faltam)
                    msg_mat = f"; Faltam matérias: {faltam_str}" if faltam else ""
                    resultado['mensagem_requisito'] = f"Precisa de {req['kp']} KP, {req['cliques']} estudos{msg_mat} para avançar!"
    # Botão Todas as Matérias
    if botao_todas_materias.is_clicked(evento):
        resultado['estado_atual'] = 'materias'
    # Botões de eventos
    if botao_evento_festa.is_clicked(evento):
        resultado['evento_ativo'] = EVENTO_FESTA
        resultado['mensagem_evento'] = "Você exagerou essa noite e está de ressaca!"
        resultado['bloqueio_click'] = True
        resultado['perder_kp'] = True
    elif botao_evento_quiz.is_clicked(evento):
        resultado['quiz_ativo'] = True
        # Fetch a random quiz question dynamically based on the player's course
        quizzes = get_quizzes_by_course(jogador_atual.curso)
        if not quizzes:
            quizzes = [{'pergunta': 'Sem perguntas disponíveis\npara este curso.', 'opcoes': ['OK'], 'correta': 0}]
        resultado['quiz_pergunta'] = random.choice(quizzes)
        resultado['quiz_resposta'] = None
        resultado['quiz_feedback'] = ''
        resultado['evento_ativo'] = EVENTO_QUIZ
        resultado['mensagem_evento'] = ''
    elif botao_evento_jogos.is_clicked(evento):
        resultado['estado_atual'] = 'menu_jogos'
    # Botão Sair para o Lobby
    if 'botao_sair_lobby' in locals() and botao_sair_lobby and botao_sair_lobby.is_clicked(evento):
        resultado['estado_atual'] = 'login'
    return resultado
