import pygame

def tela_login(tela, fontes, cores, curso_info, estado_inputs):
    """
    Exibe e gerencia a tela de login.
    Parâmetros:
        tela: surface do pygame
        fontes: dict com fontes necessárias
        cores: dict com cores necessárias
        curso_info: dict com cursos, índice selecionado, etc
        estado_inputs: dict com valores dos campos, input_ativo, etc
    Retorna:
        dict com possíveis mudanças de estado, campos atualizados, e jogador criado (se login for concluído)
    """
    # Desempacotar parâmetros
    fonte_botao = fontes['fonte_botao']
    fonte_input = fontes['fonte_input']
    fonte_semestre_login = fontes['fonte_semestre_login']
    BRANCO = cores['BRANCO']
    COR_BOTAO = cores['COR_BOTAO']
    COR_INPUT_ATIVO = cores['COR_INPUT_ATIVO']
    COR_INPUT_INATIVO = cores['COR_INPUT_INATIVO']
    PRETO = cores['PRETO']
    cursos_disponiveis = curso_info['cursos_disponiveis']
    curso_selecionado_index = curso_info['curso_selecionado_index']
    input_nome_rect = estado_inputs['input_nome_rect']
    input_idade_rect = estado_inputs['input_idade_rect']
    input_curso_rect = estado_inputs['input_curso_rect']
    botao_iniciar_jogo_rect = estado_inputs['botao_iniciar_jogo_rect']
    nome_jogador_input = estado_inputs['nome_jogador_input']
    idade_jogador_input = estado_inputs['idade_jogador_input']
    input_ativo = estado_inputs['input_ativo']
    PADDING_LABEL_INPUT = estado_inputs['PADDING_LABEL_INPUT']

    # Fundo
    if 'imagem_fundo_login' in estado_inputs and estado_inputs['imagem_fundo_login']:
        tela.blit(estado_inputs['imagem_fundo_login'], (0, 0))
        overlay = pygame.Surface(tela.get_size(), pygame.SRCALPHA)
        overlay.fill((0, 0, 40, 120))
        tela.blit(overlay, (0, 0))
    else:
        tela.fill((180, 200, 230))

    # Título
    cor_titulo_login = (255, 255, 255)
    titulo_login = fonte_botao.render("Univassouras", True, cor_titulo_login)
    titulo_login_rect = titulo_login.get_rect(center=(tela.get_width() // 2, 70))
    tela.blit(titulo_login, titulo_login_rect)
    pygame.draw.line(tela, (255,255,255), (tela.get_width()//2-120, 110), (tela.get_width()//2+120, 110), 3)

    # Labels e inputs
    label_nome = fonte_input.render("Nome:", True, BRANCO)
    pos_x_label_nome = input_nome_rect.x - label_nome.get_width() - PADDING_LABEL_INPUT
    pos_y_label_nome = input_nome_rect.y + (input_nome_rect.height - label_nome.get_height()) // 2
    tela.blit(label_nome, (pos_x_label_nome, pos_y_label_nome))
    desenhar_texto_input(tela, nome_jogador_input, input_nome_rect, fonte_input, COR_INPUT_ATIVO if input_ativo == 'nome' else COR_INPUT_INATIVO, PRETO)

    label_idade = fonte_input.render("Idade:", True, BRANCO)
    pos_x_label_idade = input_idade_rect.x - label_idade.get_width() - PADDING_LABEL_INPUT
    pos_y_label_idade = input_idade_rect.y + (input_idade_rect.height - label_idade.get_height()) // 2
    tela.blit(label_idade, (pos_x_label_idade, pos_y_label_idade))
    desenhar_texto_input(tela, idade_jogador_input, input_idade_rect, fonte_input, COR_INPUT_ATIVO if input_ativo == 'idade' else COR_INPUT_INATIVO, PRETO)

    label_curso = fonte_input.render("Curso:", True, BRANCO)
    pos_x_label_curso = input_curso_rect.x - label_curso.get_width() - PADDING_LABEL_INPUT
    pos_y_label_curso = input_curso_rect.y + (input_curso_rect.height - label_curso.get_height()) // 2
    tela.blit(label_curso, (pos_x_label_curso, pos_y_label_curso))
    desenhar_texto_input(tela, cursos_disponiveis[curso_selecionado_index], input_curso_rect, fonte_input, COR_INPUT_ATIVO if input_ativo == 'curso' else COR_INPUT_INATIVO, PRETO)

    # Botão Iniciar Jogo
    pygame.draw.rect(tela, COR_BOTAO, botao_iniciar_jogo_rect)
    texto_iniciar = fonte_semestre_login.render("Iniciar Jogo", True, BRANCO)
    texto_iniciar_rect = texto_iniciar.get_rect(center=botao_iniciar_jogo_rect.center)
    tela.blit(texto_iniciar, texto_iniciar_rect)

    # Dropdown de cursos
    desenhar_dropdown(tela, cursos_disponiveis, curso_selecionado_index, input_curso_rect, fonte_input, (230, 230, 255), COR_INPUT_ATIVO, PRETO)

    # Não trata eventos aqui, apenas desenha. Eventos devem ser tratados no main e os estados repassados.
    # Retorna None (pode ser expandido depois para retornar mudanças de estado)
    return None

# Funções utilitárias (copiadas do main.py)
def desenhar_texto_input(surface, texto, rect, fonte_usada, cor_borda, cor_texto):
    shadow_rect = rect.move(2, 2)
    pygame.draw.rect(surface, (180, 180, 220), shadow_rect, border_radius=10)
    pygame.draw.rect(surface, (230, 230, 255), rect, border_radius=10)
    pygame.draw.rect(surface, cor_borda, rect, 2, border_radius=10)
    texto_surface = fonte_usada.render(texto, True, cor_texto)
    surface.blit(texto_surface, (rect.x + 8, rect.y + (rect.height - texto_surface.get_height()) // 2))

def desenhar_dropdown(surface, cursos, index, rect, fonte, cor_fundo, cor_borda, cor_texto):
    pygame.draw.rect(surface, cor_fundo, rect, border_radius=5)
    pygame.draw.rect(surface, cor_borda, rect, 2, border_radius=5)
    texto = fonte.render(cursos[index], True, cor_texto)
    surface.blit(texto, (rect.x + 10, rect.y + (rect.height - texto.get_height()) // 2))

def tratar_eventos_login(evento, estado_inputs, curso_info, cursos_disponiveis):
    """
    Trata eventos da tela de login e atualiza os estados dos campos.
    Retorna um dicionário com possíveis mudanças (inputs, curso, jogador, estado).
    """
    resultado = {}
    input_ativo = estado_inputs['input_ativo']
    nome_jogador_input = estado_inputs['nome_jogador_input']
    idade_jogador_input = estado_inputs['idade_jogador_input']
    curso_selecionado_index = curso_info['curso_selecionado_index']
    input_nome_rect = estado_inputs['input_nome_rect']
    input_idade_rect = estado_inputs['input_idade_rect']
    input_curso_rect = estado_inputs['input_curso_rect']
    botao_iniciar_jogo_rect = estado_inputs['botao_iniciar_jogo_rect']

    if evento.type == pygame.MOUSEBUTTONDOWN:
        if evento.button == 1:
            if input_nome_rect.collidepoint(evento.pos):
                input_ativo = 'nome'
            elif input_idade_rect.collidepoint(evento.pos):
                input_ativo = 'idade'
            elif input_curso_rect.collidepoint(evento.pos):
                input_ativo = 'curso'
            elif botao_iniciar_jogo_rect.collidepoint(evento.pos):
                if nome_jogador_input and idade_jogador_input:
                    resultado['iniciar_jogo'] = True
            else:
                input_ativo = None
        # Dropdown de curso
        if input_curso_rect.collidepoint(evento.pos):
            curso_selecionado_index = (curso_selecionado_index + 1) % len(cursos_disponiveis)
    elif evento.type == pygame.KEYDOWN:
        if input_ativo:
            if evento.key == pygame.K_BACKSPACE:
                if input_ativo == 'nome':
                    nome_jogador_input = nome_jogador_input[:-1]
                elif input_ativo == 'idade':
                    idade_jogador_input = idade_jogador_input[:-1]
            elif evento.key == pygame.K_TAB:
                ordem = ['nome', 'idade', 'curso']
                idx = ordem.index(input_ativo)
                input_ativo = ordem[(idx + 1) % len(ordem)]
            elif evento.key == pygame.K_RETURN:
                if nome_jogador_input and idade_jogador_input:
                    resultado['iniciar_jogo'] = True
                else:
                    ordem = ['nome', 'idade', 'curso']
                    idx = ordem.index(input_ativo)
                    input_ativo = ordem[(idx + 1) % len(ordem)]
            else:
                if input_ativo == 'nome' and len(nome_jogador_input) < 20:
                    nome_jogador_input += evento.unicode
                elif input_ativo == 'idade' and len(idade_jogador_input) < 3 and evento.unicode.isdigit():
                    idade_jogador_input += evento.unicode
        # Setas para navegar no dropdown
        if input_ativo == 'curso':
            if evento.key == pygame.K_UP:
                curso_selecionado_index = (curso_selecionado_index - 1) % len(cursos_disponiveis)
            elif evento.key == pygame.K_DOWN:
                curso_selecionado_index = (curso_selecionado_index + 1) % len(cursos_disponiveis)
    # Retorna os novos estados
    resultado.update({
        'input_ativo': input_ativo,
        'nome_jogador_input': nome_jogador_input,
        'idade_jogador_input': idade_jogador_input,
        'curso_selecionado_index': curso_selecionado_index
    })
    return resultado
