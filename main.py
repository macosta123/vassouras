#Victor Moreira Araujo da Costa - 202413867


import pygame
from jogador import Jogador # Importa a nova classe
import random
from botoes import Button  # Importa a classe Button do novo módulo
from telas.tela_login import tela_login
from telas.tela_jogo import tela_jogo, tratar_eventos_jogo
from telas.tela_materias import desenhar_tela_materias, tratar_eventos_materias
from telas.tela_menu_jogos import tela_menu_jogos, tratar_eventos_menu_jogos
from utils import desenhar_texto_input, desenhar_dropdown
from quiz import get_quizzes_by_course
from minigame_par_ou_impar import minigame_par_ou_impar
from minigame_ppt import minigame_ppt

# Importando constantes e funções utilitárias
from config import (
    PRETO, BRANCO, CINZA, COR_BOTAO, COR_BOTAO_UPGRADE, COR_BOTAO_GERADOR, COR_BOTAO_SEMESTRE,
    COR_INPUT_ATIVO, COR_INPUT_INATIVO, COR_TEXTO_INPUT, LARGURA_TELA, ALTURA_TELA,
    LARGURA_BOTAO_ESTUDAR, ALTURA_BOTAO_ESTUDAR, LARGURA_BOTAO_UPGRADE, ALTURA_BOTAO_UPGRADE,
    LARGURA_BOTAO_GERADOR, ALTURA_BOTAO_GERADOR, LARGURA_BOTAO_AVANCAR_SEMESTRE, ALTURA_BOTAO_AVANCAR_SEMESTRE,
    LARGURA_INPUT, ALTURA_INPUT, PADDING_INPUT, PADDING_LABEL_INPUT, LARGURA_BOTAO_INICIAR, ALTURA_BOTAO_INICIAR,
    LARGURA_BOTAO_MATERIAS, ALTURA_BOTAO_MATERIAS, REQUISITOS_SEMESTRE, CURSOS_DISPONIVEIS,
    FATOR_AUMENTO_CUSTO_SEMESTRE, OBJETIVO_SEMESTRES, CUSTO_UPGRADE_LIVROS, BONUS_UPGRADE_LIVROS,
    CUSTO_GERADOR_GRUPO, BONUS_KPS_GERADOR_GRUPO, TELA_LOGIN, TELA_JOGO, TELA_MATERIAS, TELA_MENU_JOGOS,
    EVENTO_NENHUM, EVENTO_FESTA, EVENTO_QUIZ
)
# a. Inicializar o Pygame e criar uma janela de jogo
pygame.init()
LARGURA_TELA = 800
ALTURA_TELA = 600
tela = pygame.display.set_mode((LARGURA_TELA, ALTURA_TELA))
pygame.display.set_caption("univassouras")

# Carregar imagem do evento festa (após definir LARGURA_TELA e ALTURA_TELA)
try:
    imagem_festa = pygame.image.load("assets/festa.png")
    imagem_festa_full = pygame.transform.scale(imagem_festa, (LARGURA_TELA, ALTURA_TELA))  # Versão tela cheia
    imagem_festa = pygame.transform.scale(imagem_festa, (350, 350))  # Versão menor (caso queira usar em outros lugares)
except pygame.error as e:
    print(f"Erro ao carregar imagem festa.png: {e}")
    imagem_festa = None

# Parte 1: Configuração básica do Pygame e Loop Principal

# a. Inicializar o Pygame e criar uma janela de jogo
pygame.init()
LARGURA_TELA = 800
ALTURA_TELA = 600
tela = pygame.display.set_mode((LARGURA_TELA, ALTURA_TELA))
pygame.display.set_caption("univassouras")

# b. Implementar um game loop básico
rodando = True
clock = pygame.time.Clock()
FPS = 30

# Estados do Jogo
TELA_LOGIN = "login"
TELA_JOGO = "jogo"
TELA_MATERIAS = "materias"
TELA_MENU_JOGOS = "menu_jogos"
estado_atual = TELA_LOGIN

# --- FLAG PARA IGNORAR PRIMEIRO CLIQUE NO MENU DE JOGOS ---
ignorar_primeiro_clique_menu_jogos = False

# Carregar imagens de fundo
try:
    imagem_fundo_login_original = pygame.image.load("assets/login_background.png") # Agora na pasta assets
    imagem_fundo_jogo_original = pygame.image.load("assets/game_background.png")   # Agora na pasta assets

    # Redimensionar para o tamanho da tela
    imagem_fundo_login = pygame.transform.scale(imagem_fundo_login_original, (LARGURA_TELA, ALTURA_TELA))
    imagem_fundo_jogo = pygame.transform.scale(imagem_fundo_jogo_original, (LARGURA_TELA, ALTURA_TELA))
except pygame.error as e:
    print(f"Erro ao carregar imagens de fundo: {e}")
    print("O jogo continuará com fundo cinza.")
    imagem_fundo_login = None
    imagem_fundo_jogo = None

# Variáveis de configuração do jogo (podem ser movidas para uma classe de config no futuro)
# Upgrade de Clique: Livros Melhores
custo_upgrade_livros = 50
bonus_upgrade_livros = 1

# Gerador Automático: Grupo de Estudo
custo_gerador_grupo = 200
bonus_kps_gerador_grupo = 1

# Progressão (Semestres)
fator_aumento_custo_semestre = 1.75
objetivo_semestres = 8

# Variáveis da Tela de Login
nome_jogador_input = ""
idade_jogador_input = ""
# Define a list of predefined courses
cursos_disponiveis = ["Engenharia de Software", "Medicina", "Direito", "Arquitetura", "T.I"]
curso_selecionado_index = 0  # Index of the currently selected course

jogador_atual = None # Será uma instância da classe Jogador

input_ativo = None # 'nome', 'idade', 'curso', ou None

botao_voltar_materias = None # Variável para armazenar o botão voltar da tela de matérias

# c. Um retângulo desenhável que servirá como botão "Estudar"
LARGURA_BOTAO_ESTUDAR = 150
ALTURA_BOTAO_ESTUDAR = 80
botao_estudar_rect = pygame.Rect(
    (LARGURA_TELA - LARGURA_BOTAO_ESTUDAR) // 2,
    (ALTURA_TELA - ALTURA_BOTAO_ESTUDAR) // 2,
    LARGURA_BOTAO_ESTUDAR,
    ALTURA_BOTAO_ESTUDAR
)

# 2. Retângulo para o Botão de Upgrade "Livros Melhores"
LARGURA_BOTAO_UPGRADE = 150
ALTURA_BOTAO_UPGRADE = 40
botao_upgrade_livros_rect = pygame.Rect(
    LARGURA_TELA - LARGURA_BOTAO_UPGRADE - 10, # Alinhado à direita
    10, # Perto do topo
    LARGURA_BOTAO_UPGRADE,
    ALTURA_BOTAO_UPGRADE
)

# 2. Retângulo para o Botão de Compra do Gerador "Grupo de Estudo"
LARGURA_BOTAO_GERADOR = 150
ALTURA_BOTAO_GERADOR = 40
botao_gerador_grupo_rect = pygame.Rect(
    LARGURA_TELA - LARGURA_BOTAO_GERADOR - 10, # Alinhado à direita
    botao_upgrade_livros_rect.bottom + 10, # Abaixo do botão de upgrade
    LARGURA_BOTAO_GERADOR,
    ALTURA_BOTAO_GERADOR
)

# Botão para Avançar Semestre
LARGURA_BOTAO_AVANCAR_SEMESTRE = 250
ALTURA_BOTAO_AVANCAR_SEMESTRE = 60
botao_avancar_semestre_rect = pygame.Rect(
    (LARGURA_TELA - LARGURA_BOTAO_AVANCAR_SEMESTRE) // 2, # Centralizado horizontalmente
    ALTURA_TELA - ALTURA_BOTAO_AVANCAR_SEMESTRE - 60, # Perto da parte inferior
    LARGURA_BOTAO_AVANCAR_SEMESTRE,
    ALTURA_BOTAO_AVANCAR_SEMESTRE
)

# Elementos da Tela de Login
LARGURA_INPUT = 300
ALTURA_INPUT = 40
PADDING_INPUT = 10
PADDING_LABEL_INPUT = 10 # Espaçamento entre o label e a caixa de input

input_nome_rect = pygame.Rect((LARGURA_TELA - LARGURA_INPUT) // 2, 150, LARGURA_INPUT, ALTURA_INPUT)
input_idade_rect = pygame.Rect((LARGURA_TELA - LARGURA_INPUT) // 2, input_nome_rect.bottom + PADDING_INPUT, LARGURA_INPUT, ALTURA_INPUT)
# Update the input_curso_rect to act as the dropdown menu
input_curso_rect = pygame.Rect((LARGURA_TELA - LARGURA_INPUT) // 2, input_idade_rect.bottom + PADDING_INPUT, LARGURA_INPUT, ALTURA_INPUT)

LARGURA_BOTAO_INICIAR = 200
ALTURA_BOTAO_INICIAR = 50
botao_iniciar_jogo_rect = pygame.Rect(
    (LARGURA_TELA - LARGURA_BOTAO_INICIAR) // 2,
    input_curso_rect.bottom + PADDING_INPUT * 3,
    LARGURA_BOTAO_INICIAR,
    ALTURA_BOTAO_INICIAR
)

# Botão para abrir a aba de todas as matérias
LARGURA_BOTAO_MATERIAS = 100
ALTURA_BOTAO_MATERIAS = 40
# A criação do botão botao_todas_materias foi movida para depois da definição das fontes

# e. Renderizar o valor atual de pontos_de_conhecimento na tela
# Configuração da fonte
try:
    fonte = pygame.font.Font(None, 36) # Fonte padrão, tamanho 36
    fonte_botao = pygame.font.Font(None, 48)
    fonte_upgrade = pygame.font.Font(None, 24) # Fonte menor para texto de upgrade
    fonte_status_materias = pygame.font.Font(None, 28) # Fonte para status na tela de matérias
    fonte_semestre_login = pygame.font.Font(None, 30) # Renomeado para evitar conflito
    fonte_input = pygame.font.Font(None, 32)
except pygame.error as e:
    print(f"Erro ao carregar a fonte padrão: {e}. Usando fonte do sistema.")
    fonte = pygame.font.SysFont(None, 36)
    fonte_botao = pygame.font.SysFont(None, 48)
    fonte_upgrade = pygame.font.SysFont(None, 24)
    fonte_status_materias = pygame.font.SysFont(None, 28)
    fonte_semestre_login = pygame.font.SysFont(None, 30)
    fonte_input = pygame.font.SysFont(None, 32)

# Substituir os retângulos dos botões principais por instâncias de Button
botao_estudar = Button(
    rect=(
        (LARGURA_TELA - LARGURA_BOTAO_ESTUDAR) // 2,
        (ALTURA_TELA - ALTURA_BOTAO_ESTUDAR) // 2,
        LARGURA_BOTAO_ESTUDAR,
        ALTURA_BOTAO_ESTUDAR
    ),
    color=COR_BOTAO,
    text="Estudar",
    font=fonte_botao
)
botao_upgrade_livros = Button(
    rect=(LARGURA_TELA - LARGURA_BOTAO_UPGRADE - 30, 20, LARGURA_BOTAO_UPGRADE + 40, ALTURA_BOTAO_UPGRADE + 20),
    color=COR_BOTAO_UPGRADE,
    text="Livros Melhores\nCusto: 50 KP\nBônus: +1 KP/clique",
    font=fonte_upgrade,
    text_color=BRANCO
)
botao_gerador_grupo = Button(
    rect=(LARGURA_TELA - LARGURA_BOTAO_GERADOR - 50, botao_upgrade_livros.rect.bottom + 20, LARGURA_BOTAO_GERADOR + 60, ALTURA_BOTAO_GERADOR + 20),
    color=COR_BOTAO_GERADOR,
    text="Grupo de Estudo\nCusto: 200 KP\nGera: +1 KP/s",
    font=fonte_upgrade,
    text_color=BRANCO
)
botao_avancar_semestre = Button(
    rect=((LARGURA_TELA - 200) // 2, ALTURA_TELA - 70 - 60, 200, 70),
    color=COR_BOTAO_SEMESTRE,
    text="Avancar Semestre",
    font=fonte_semestre_login,
    text_color=BRANCO,
    shadow=False
)
# Criação do botão Todas as Matérias após definição das fontes
botao_todas_materias = Button(
    rect=(30, 30, LARGURA_BOTAO_MATERIAS, ALTURA_BOTAO_MATERIAS),
    color=(60, 60, 180),
    text="Todas as Matérias",
    font=fonte_semestre_login,
    text_color=BRANCO
)

# --- NOVOS REQUISITOS PARA AVANÇAR DE SEMESTRE ---
REQUISITOS_SEMESTRE = {
    1: {"kp": 100, "cliques": 10},
    2: {"kp": 200, "cliques": 20},
    3: {"kp": 350, "cliques": 30},
    4: {"kp": 500, "cliques": 40},
    5: {"kp": 700, "cliques": 50},
    6: {"kp": 950, "cliques": 60},
    7: {"kp": 1200, "cliques": 70},
    8: {"kp": 1500, "cliques": 80},
}

# Progresso do jogador nas matérias
if not hasattr(Jogador, 'materias_concluidas'):
    Jogador.materias_concluidas = {}
    def concluir_materia(self, semestre, materia_nome):
        if semestre not in self.materias_concluidas:
            self.materias_concluidas[semestre] = set()
        self.materias_concluidas[semestre].add(materia_nome)
    Jogador.concluir_materia = concluir_materia

# Função para tentar concluir uma matéria (agora usando o método da classe Jogador)
def tentar_concluir_materia(jogador, semestre, materia):
    global materia_msg
    # Add debug message to log materias_concluidas after attempting to complete a subject
    if jogador.comprar_materia(semestre, materia):
        materia_msg = f"Matéria '{materia['nome']}' concluída!"
        print(f"Matérias concluídas no semestre {semestre}: {jogador.materias_concluidas[semestre]}")
        return True
    else:
        if materia["nome"] in jogador.materias_concluidas.get(semestre, set()):
            materia_msg = f"Matéria '{materia['nome']}' já concluída."
        else:
            materia_msg = f"Precisa de {materia['kp']} KP para concluir '{materia['nome']}'!"
        return False

# Mensagem de requisitos não atendidos
mensagem_requisito = ""
mensagem_requisito_timer = 2

# Eventos aleatórios
EVENTO_NENHUM = 0
EVENTO_FESTA = 1
EVENTO_QUIZ = 2

evento_ativo = EVENTO_NENHUM
evento_timer = 0
mensagem_evento = ""
boost_kps = 0
boost_kps_timer = 0
boost_kps_duracao = 0
bloqueio_click = False


# Inicialização para evitar NameError
botoes_materias = []
botao_voltar_materias = None
scroll_offset_materias = 0  # Novo: controle do scroll da tela de matérias
min_scroll_materias = 0     # Novo: limite inferior do scroll

# Mensagem de conclusão de matéria temporizada
materia_msg = ""
materia_msg_timer = 0

# Função para desenhar o menu dropdown
def desenhar_dropdown(surface, cursos, index, rect, fonte, cor_fundo, cor_borda, cor_texto):
    pygame.draw.rect(surface, cor_fundo, rect, border_radius=5)
    pygame.draw.rect(surface, cor_borda, rect, 2, border_radius=5)
    texto = fonte.render(cursos[index], True, cor_texto)
    surface.blit(texto, (rect.x + 10, rect.y + (rect.height - texto.get_height()) // 2))

# Adicionar botões de escolha de evento para testes
# NOVO: Definir posição dos botões na box inferior direita
BOX_EVENTOS_LARG = 100
BOX_EVENTOS_ALT = 180
BOX_EVENTOS_PADDING = 15
box_eventos_rect = pygame.Rect(
    LARGURA_TELA - BOX_EVENTOS_LARG - 20,
    ALTURA_TELA - BOX_EVENTOS_ALT - 20,
    BOX_EVENTOS_LARG,
    BOX_EVENTOS_ALT
)
# Botões alinhados verticalmente dentro da box
botao_evento_festa = Button(
    rect=(box_eventos_rect.x + 10, box_eventos_rect.y + 15, 80, 40),
    color=(200,0,0), text="Festa", font=fonte_upgrade, text_color=BRANCO)
botao_evento_quiz = Button(
    rect=(box_eventos_rect.x + 10, box_eventos_rect.y + 65, 80, 40),
    color=(0,120,255), text="Quiz", font=fonte_upgrade, text_color=BRANCO)
botao_evento_jogos = Button(
    rect=(box_eventos_rect.x + 10, box_eventos_rect.y + 115, 80, 40),
    color=(200,120,0), text="Jogos", font=fonte_upgrade, text_color=BRANCO)

# --- QUIZ ---
quiz_ativo = False
quiz_pergunta = None
quiz_resposta = None
quiz_feedback = ''
quiz_feedback_timer = 0

# Função para disparar eventos aleatórios
# Agora só dispara evento de Festa aleatoriamente

def checar_evento():
    global evento_ativo, evento_timer, mensagem_evento, boost_kps, boost_kps_timer, boost_kps_duracao, bloqueio_click
    if evento_ativo == EVENTO_NENHUM and random.random() < 0.0:  # 20% de chance por frame para testes
        evento_ativo = EVENTO_FESTA
        evento_timer = pygame.time.get_ticks()
        mensagem_evento = "Você exagerou essa noite e está de ressaca!"
        bloqueio_click = True
        # Perde 30% do KP atual
        if jogador_atual:
            jogador_atual.pontos_de_conhecimento = int(jogador_atual.pontos_de_conhecimento * 0.7)

# --- LOOP PRINCIPAL DO JOGO ---
while rodando:
    # Para a geração de KP por segundo baseada no tempo real
    delta_tempo = clock.get_time() / 1000.0 # Tempo desde o último frame em segundos

    # Atualiza KP por segundo do jogador
    if estado_atual == TELA_JOGO and jogador_atual:
        jogador_atual.atualizar_kp_automatico(delta_tempo)

    checar_evento()  # Ativa eventos aleatórios

   
    # --- MINIGAME PAR OU ÍMPAR ---
    if estado_atual == 'minigame_par_ou_impar':
        pygame.event.clear()
        resultado = minigame_par_ou_impar(tela, fonte_botao, fonte_upgrade, LARGURA_TELA, ALTURA_TELA, jogador_atual.pontos_de_conhecimento)
        if resultado == 'voltar':
            estado_atual = TELA_MENU_JOGOS
            mouse_aguardando_soltar = True  # Aguarda mouse soltar antes de aceitar novo clique
            pygame.display.flip()
            clock.tick(FPS)
            continue  # <-- impede processamento de eventos do menu
        elif resultado:
            try:
                status, valor_apostado, valor_ganho = resultado
                jogador_atual.pontos_de_conhecimento += valor_ganho
                materia_msg = f"{'Ganhou' if valor_ganho>0 else 'Perdeu'} {abs(valor_ganho)} KP no Par ou Ímpar!"
                materia_msg_timer = pygame.time.get_ticks()
            except Exception:
                pass
            estado_atual = TELA_MENU_JOGOS
            mouse_aguardando_soltar = True  # Aguarda mouse soltar antes de aceitar novo clique
            pygame.display.flip()
            clock.tick(FPS)
            continue  # <-- impede processamento de eventos do menu

    # --- MINIGAME PEDRA PAPEL OU TESOURA ---
    if estado_atual == 'minigame_pedra_papel_tesoura':
        pygame.event.clear()
        resultado = minigame_ppt(tela, fonte_botao, fonte_upgrade, LARGURA_TELA, ALTURA_TELA, jogador_atual.pontos_de_conhecimento)
        if resultado == 'voltar':
            estado_atual = TELA_MENU_JOGOS
            mouse_aguardando_soltar = True  # Aguarda mouse soltar antes de aceitar novo clique
            pygame.display.flip()
            clock.tick(FPS)
            continue  # <-- impede processamento de eventos do menu
        elif resultado:
            try:
                status, valor_apostado, valor_ganho = resultado
                jogador_atual.pontos_de_conhecimento += valor_ganho
                materia_msg = f"{'Ganhou' if valor_ganho>0 else 'Perdeu'} {abs(valor_ganho)} KP no Pedra Papel Tesoura!"
                materia_msg_timer = pygame.time.get_ticks()
            except Exception:
                pass
            estado_atual = TELA_MENU_JOGOS
            mouse_aguardando_soltar = True  # Aguarda mouse soltar antes de aceitar novo clique
            pygame.display.flip()
            clock.tick(FPS)
            continue  # <-- impede processamento de eventos do menu

    # b. Lidar com o evento de fechar a janela
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False

        mouse_pos = pygame.mouse.get_pos()  # Atualiza mouse_pos para cada evento
        botao_estudar.update_hover(mouse_pos)
        botao_upgrade_livros.update_hover(mouse_pos)
        botao_gerador_grupo.update_hover(mouse_pos)
        botao_avancar_semestre.update_hover(mouse_pos)
        botao_todas_materias.update_hover(mouse_pos)
        botao_evento_festa.update_hover(mouse_pos)
        botao_evento_quiz.update_hover(mouse_pos)
        botao_evento_jogos.update_hover(mouse_pos)
        if estado_atual == TELA_MATERIAS and botao_voltar_materias:
            botao_voltar_materias.update_hover(mouse_pos)

        # --- NOVO: Scroll da tela de matérias tratado aqui ---
        if estado_atual == TELA_MATERIAS:
            if evento.type == pygame.MOUSEBUTTONDOWN:
                if evento.button == 4:  # Scroll up
                    scroll_offset_materias = min(scroll_offset_materias + 40, 0)
                elif evento.button == 5:  # Scroll down
                    scroll_offset_materias = max(scroll_offset_materias - 40, min_scroll_materias)

        if estado_atual == TELA_LOGIN:
            from telas.tela_login import tratar_eventos_login
            fontes = {
                'fonte_botao': fonte_botao,
                'fonte_input': fonte_input,
                'fonte_semestre_login': fonte_semestre_login
            }
            cores = {
                'BRANCO': BRANCO,
                'COR_BOTAO': COR_BOTAO,
                'COR_INPUT_ATIVO': COR_INPUT_ATIVO,
                'COR_INPUT_INATIVO': COR_INPUT_INATIVO,
                'PRETO': PRETO
            }
            curso_info = {
                'cursos_disponiveis': cursos_disponiveis,
                'curso_selecionado_index': curso_selecionado_index
            }
            estado_inputs = {
                'input_nome_rect': input_nome_rect,
                'input_idade_rect': input_idade_rect,
                'input_curso_rect': input_curso_rect,
                'botao_iniciar_jogo_rect': botao_iniciar_jogo_rect,
                'nome_jogador_input': nome_jogador_input,
                'idade_jogador_input': idade_jogador_input,
                'input_ativo': input_ativo,
                'PADDING_LABEL_INPUT': PADDING_LABEL_INPUT,
                'imagem_fundo_login': imagem_fundo_login if 'imagem_fundo_login' in locals() else None
            }
            resultado = tratar_eventos_login(evento, estado_inputs, curso_info, cursos_disponiveis)
            input_ativo = resultado['input_ativo']
            nome_jogador_input = resultado['nome_jogador_input']
            idade_jogador_input = resultado['idade_jogador_input']
            curso_selecionado_index = resultado['curso_selecionado_index']
            if resultado.get('iniciar_jogo'):
                curso_selecionado = cursos_disponiveis[curso_selecionado_index]
                jogador_atual = Jogador(nome_jogador_input, idade_jogador_input, curso_selecionado)
                from config import MATERIAS_CURSOS
                materias_curso_atual = MATERIAS_CURSOS.get(curso_selecionado, {})
                estado_atual = TELA_JOGO

        elif estado_atual == TELA_JOGO:
            # Modularizado: tratamento de eventos da tela principal
            resultado_jogo = tratar_eventos_jogo(
                evento, mouse_pos, jogador_atual, bloqueio_click,
                botao_estudar, botao_upgrade_livros, botao_gerador_grupo, botao_avancar_semestre,
                botao_todas_materias, botao_evento_festa, botao_evento_quiz, botao_evento_jogos,
                materias_curso_atual, REQUISITOS_SEMESTRE, objetivo_semestres,
                estado_atual, quiz_ativo, quiz_pergunta, get_quizzes_by_course, random,
                EVENTO_FESTA, EVENTO_QUIZ
            )
            # Aplicar efeitos do resultado
            if resultado_jogo.get('tentar_concluir'):
                semestre_atual, materia = resultado_jogo['tentar_concluir']
                tentar_concluir_materia(jogador_atual, semestre_atual, materia)
            if resultado_jogo.get('avancar_semestre'):
                jogador_atual.avancar_semestre(objetivo_semestres, fator_aumento_custo_semestre)
                mensagem_requisito = ""
            if resultado_jogo.get('mensagem_requisito'):
                mensagem_requisito = resultado_jogo['mensagem_requisito']
                mensagem_requisito_timer = pygame.time.get_ticks()
            if resultado_jogo.get('estado_atual') == 'materias':
                estado_atual = TELA_MATERIAS
            if resultado_jogo.get('estado_atual') == 'menu_jogos':
                estado_atual = TELA_MENU_JOGOS
            if resultado_jogo.get('evento_ativo') == EVENTO_FESTA:
                evento_ativo = EVENTO_FESTA
                evento_timer = pygame.time.get_ticks()
                mensagem_evento = resultado_jogo.get('mensagem_evento', "")
                bloqueio_click = True
                if resultado_jogo.get('perder_kp') and jogador_atual:
                    jogador_atual.pontos_de_conhecimento = int(jogador_atual.pontos_de_conhecimento * 0.7)
            if resultado_jogo.get('evento_ativo') == EVENTO_QUIZ:
                quiz_ativo = True
                quiz_pergunta = resultado_jogo.get('quiz_pergunta')
                quiz_resposta = resultado_jogo.get('quiz_resposta')
                quiz_feedback = resultado_jogo.get('quiz_feedback')
                quiz_feedback_timer = 0
                evento_ativo = EVENTO_QUIZ
                evento_timer = pygame.time.get_ticks()
                mensagem_evento = resultado_jogo.get('mensagem_evento', "")
                boost_kps = 0
                boost_kps_timer = 0
                boost_kps_duracao = 0

        elif estado_atual == TELA_MATERIAS:
            from telas.tela_materias import tratar_eventos_materias
            resultado_materias = tratar_eventos_materias(evento, mouse_pos, botao_voltar_materias, botoes_materias, jogador_atual)
            if resultado_materias.get('voltar'):
                estado_atual = TELA_JOGO
            if resultado_materias.get('materia_msg'):
                materia_msg = resultado_materias['materia_msg']
                materia_msg_timer = pygame.time.get_ticks()

        # Ajustar a lógica de eventos para o dropdown
        if evento.type == pygame.MOUSEBUTTONDOWN:
            if estado_atual == TELA_LOGIN:
                if input_curso_rect.collidepoint(evento.pos):
                    curso_selecionado_index = (curso_selecionado_index + 1) % len(cursos_disponiveis)

        # Adicionar suporte para alterar o curso com as setas do teclado
        if evento.type == pygame.KEYDOWN:
            if estado_atual == TELA_LOGIN and input_ativo == 'curso':
                if evento.key == pygame.K_UP:
                    curso_selecionado_index = (curso_selecionado_index - 1) % len(cursos_disponiveis)
                elif evento.key == pygame.K_DOWN:
                    curso_selecionado_index = (curso_selecionado_index + 1) % len(cursos_disponiveis)

    # d. Preencher a tela com uma cor de fundo a cada frame

    if estado_atual == TELA_LOGIN:
        # Chama a função modularizada da tela de login
        fontes = {
            'fonte_botao': fonte_botao,
            'fonte_input': fonte_input,
            'fonte_semestre_login': fonte_semestre_login
        }
        cores = {
            'BRANCO': BRANCO,
            'COR_BOTAO': COR_BOTAO,
            'COR_INPUT_ATIVO': COR_INPUT_ATIVO,
            'COR_INPUT_INATIVO': COR_INPUT_INATIVO,
            'PRETO': PRETO
        }
        curso_info = {
            'cursos_disponiveis': cursos_disponiveis,
            'curso_selecionado_index': curso_selecionado_index
        }
        estado_inputs = {
            'input_nome_rect': input_nome_rect,
            'input_idade_rect': input_idade_rect,
            'input_curso_rect': input_curso_rect,
            'botao_iniciar_jogo_rect': botao_iniciar_jogo_rect,
            'nome_jogador_input': nome_jogador_input,
            'idade_jogador_input': idade_jogador_input,
            'input_ativo': input_ativo,
            'PADDING_LABEL_INPUT': PADDING_LABEL_INPUT,
            'imagem_fundo_login': imagem_fundo_login if 'imagem_fundo_login' in locals() else None
        }
        tela_login(tela, fontes, cores, curso_info, estado_inputs)

    elif estado_atual == TELA_JOGO:
        # Modularizado: desenho/renderização da tela principal
        fontes = {
            'fonte': fonte,
            'fonte_botao': fonte_botao,
            'fonte_upgrade': fonte_upgrade,
            'fonte_semestre_login': fonte_semestre_login
        }
        cores = {
            'BRANCO': BRANCO
        }
        botao_sair_lobby = tela_jogo(
            tela, fontes, cores, jogador_atual, objetivo_semestres, imagem_fundo_jogo,
            botao_estudar, botao_todas_materias, botao_upgrade_livros, botao_gerador_grupo, botao_avancar_semestre,
            materia_msg, materia_msg_timer, mensagem_requisito, mensagem_requisito_timer,
            mensagem_evento, evento_ativo, EVENTO_FESTA, imagem_festa_full, evento_timer,
            box_eventos_rect, botao_evento_festa, botao_evento_quiz, botao_evento_jogos,
            LARGURA_TELA, ALTURA_TELA
        )
        # Verifica clique no botão Sair para o Lobby
        if botao_sair_lobby and evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
            if botao_sair_lobby.is_clicked(evento):
                estado_atual = TELA_LOGIN
                jogador_atual = None
                nome_jogador_input = ""
                idade_jogador_input = ""
                curso_selecionado_index = 0
                continue

# --- RENDERIZAÇÃO DO MENU DE JOGOS (sempre que o estado for TELA_MENU_JOGOS) ---
    if estado_atual == TELA_MENU_JOGOS:
        from telas.tela_menu_jogos import tela_menu_jogos
        # Modularizado: desenho do menu de jogos
        menu_rects = tela_menu_jogos(tela, fonte_botao, fonte_upgrade, BRANCO, LARGURA_TELA, ALTURA_TELA)

    # --- DETECÇÃO DE CLIQUE DOS BOTÕES DO MENU DE JOGOS ---
    if estado_atual == TELA_MENU_JOGOS:
        from telas.tela_menu_jogos import tratar_eventos_menu_jogos
        # Debounce: só aceita clique se mouse foi solto após entrar no menu
        if 'mouse_aguardando_soltar' not in globals():
            mouse_aguardando_soltar = False
        if mouse_aguardando_soltar:
            if evento.type == pygame.MOUSEBUTTONUP and evento.button == 1:
                mouse_aguardando_soltar = False
            continue
        if evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
            acao_menu = tratar_eventos_menu_jogos(evento, mouse_pos, menu_rects)
            if acao_menu == 'minigame_par_ou_impar':
                estado_atual = 'minigame_par_ou_impar'
            elif acao_menu == 'minigame_pedra_papel_tesoura':
                estado_atual = 'minigame_pedra_papel_tesoura'
            elif acao_menu == 'voltar':
                estado_atual = TELA_JOGO
            continue

    elif estado_atual == TELA_MATERIAS:
        # Modularizado: desenho/renderização da tela de matérias
        resultado_tela_materias = desenhar_tela_materias(
            tela, fonte_botao, fonte_status_materias, jogador_atual, materias_curso_atual, LARGURA_TELA, ALTURA_TELA, scroll_offset=scroll_offset_materias
        )
        if resultado_tela_materias is not None:
            botao_voltar_materias, botoes_materias, min_scroll_materias, _ = resultado_tela_materias
        else:
            botao_voltar_materias, botoes_materias = None, []

    # Desbloquear clique após 2 segundos de ressaca (ajuste para teste)
    if evento_ativo == EVENTO_FESTA:
        if pygame.time.get_ticks() - evento_timer > 2000:
            evento_ativo = EVENTO_NENHUM
            mensagem_evento = ""
            bloqueio_click = False

    # --- QUIZ ---
    if quiz_ativo and quiz_pergunta:
        from quiz import desenhar_quiz
        rects_opcoes = desenhar_quiz(
            tela, fonte_botao, fonte_upgrade, BRANCO, quiz_pergunta, quiz_resposta, quiz_feedback, LARGURA_TELA, ALTURA_TELA
        )
    # --- DETECÇÃO DE CLIQUE NAS OPÇÕES DO QUIZ ---
    if estado_atual == TELA_JOGO and quiz_ativo and quiz_pergunta:
        from quiz import tratar_eventos_quiz
        if evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
            resultado_quiz = tratar_eventos_quiz(evento, rects_opcoes, quiz_pergunta, quiz_resposta, jogador_atual)
            quiz_resposta = resultado_quiz['quiz_resposta']
            quiz_feedback = resultado_quiz['quiz_feedback']
            if resultado_quiz['quiz_feedback_timer']:
                quiz_feedback_timer = resultado_quiz['quiz_feedback_timer']
    # --- FECHAR QUIZ APÓS FEEDBACK ---
    if estado_atual == TELA_JOGO and quiz_ativo and quiz_feedback:
        if pygame.time.get_ticks() - quiz_feedback_timer > 1500:
            quiz_ativo = False
            quiz_pergunta = None
            quiz_resposta = None
            quiz_feedback = ''
            quiz_feedback_timer = 0

      # Atualizar a tela
    pygame.display.flip()

    # b. Manter uma taxa de quadros
    clock.tick(FPS)

pygame.quit()
