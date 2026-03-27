# Configurações do Jogo

# Cores
PRETO = (0, 0, 0)
BRANCO = (255, 255, 255)
CINZA = (200, 200, 200)
COR_BOTAO = (100, 100, 255)
COR_BOTAO_UPGRADE = (0, 200, 0)
COR_BOTAO_GERADOR = (255, 165, 0)
COR_BOTAO_SEMESTRE = (75, 0, 130)
COR_INPUT_ATIVO = (100, 100, 255)
COR_INPUT_INATIVO = (150, 150, 150)
COR_TEXTO_INPUT = PRETO

# Tamanhos de botões e inputs
LARGURA_TELA = 800
ALTURA_TELA = 600
LARGURA_BOTAO_ESTUDAR = 150
ALTURA_BOTAO_ESTUDAR = 80
LARGURA_BOTAO_UPGRADE = 150
ALTURA_BOTAO_UPGRADE = 40
LARGURA_BOTAO_GERADOR = 150
ALTURA_BOTAO_GERADOR = 40
LARGURA_BOTAO_AVANCAR_SEMESTRE = 250
ALTURA_BOTAO_AVANCAR_SEMESTRE = 60
LARGURA_INPUT = 300
ALTURA_INPUT = 40
PADDING_INPUT = 10
PADDING_LABEL_INPUT = 10
LARGURA_BOTAO_INICIAR = 200
ALTURA_BOTAO_INICIAR = 50
LARGURA_BOTAO_MATERIAS = 100
ALTURA_BOTAO_MATERIAS = 40

# Requisitos de semestre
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

# Estrutura de matérias por curso
MATERIAS_CURSOS = {
    "Engenharia de Software": {
        1: [
            {"nome": "Matemática Básica", "kp": 40},
            {"nome": "Programação 1", "kp": 60}
        ],
        2: [
            {"nome": "Algoritmos", "kp": 80},
            {"nome": "Cálculo I", "kp": 120}
        ],
        3: [
            {"nome": "Estruturas de Dados", "kp": 150},
            {"nome": "Cálculo II", "kp": 200}
        ],
        4: [
            {"nome": "Banco de Dados", "kp": 200},
            {"nome": "Física I", "kp": 300}
        ],
        5: [
            {"nome": "POO", "kp": 300},
            {"nome": "Física II", "kp": 400}
        ],
        6: [
            {"nome": "Redes", "kp": 400},
            {"nome": "Engenharia de Software", "kp": 550}
        ],
        7: [
            {"nome": "IA", "kp": 500},
            {"nome": "Sistemas Operacionais", "kp": 700}
        ],
        8: [
            {"nome": "Trabalho de Conclusão", "kp": 1000}
        ]
    },
    "Medicina": {
        1: [
            {"nome": "Anatomia", "kp": 50},
            {"nome": "Biologia Celular", "kp": 60}
        ],
        2: [
            {"nome": "Fisiologia", "kp": 80},
            {"nome": "Bioquímica", "kp": 120}
        ],
        3: [
            {"nome": "Genética", "kp": 150},
            {"nome": "Histologia", "kp": 200}
        ],
        4: [
            {"nome": "Farmacologia", "kp": 200},
            {"nome": "Imunologia", "kp": 300}
        ],
        5: [
            {"nome": "Patologia", "kp": 300},
            {"nome": "Microbiologia", "kp": 400}
        ],
        6: [
            {"nome": "Clínica Médica", "kp": 400},
            {"nome": "Cirurgia", "kp": 550}
        ],
        7: [
            {"nome": "Pediatria", "kp": 500},
            {"nome": "Ginecologia", "kp": 700}
        ],
        8: [
            {"nome": "Psiquiatria", "kp": 500},
            {"nome": "Oftalmologia", "kp": 700}
        ],
        9: [
            {"nome": "Ortopedia", "kp": 500},
            {"nome": "Dermatologia", "kp": 700}
        ],
        10: [
            {"nome": "Infectologia", "kp": 500},
            {"nome": "Neurologia", "kp": 700}
        ],
        11: [
            {"nome": "Estágio Supervisionado I", "kp": 800}
        ],
        12: [
            {"nome": "Estágio Supervisionado II", "kp": 1000}
        ]
    },
    "Direito": {
        1: [
            {"nome": "Introdução ao Direito", "kp": 40},
            {"nome": "Teoria Geral do Estado", "kp": 60}
        ],
        2: [
            {"nome": "Direito Constitucional", "kp": 80},
            {"nome": "Direito Civil I", "kp": 120}
        ],
        3: [
            {"nome": "Direito Penal I", "kp": 150},
            {"nome": "Direito Administrativo", "kp": 200}
        ],
        4: [
            {"nome": "Direito Civil II", "kp": 200},
            {"nome": "Direito Penal II", "kp": 300}
        ],
        5: [
            {"nome": "Direito do Trabalho", "kp": 300},
            {"nome": "Direito Processual Civil", "kp": 400}
        ],
        6: [
            {"nome": "Direito Processual Penal", "kp": 400},
            {"nome": "Direito Empresarial", "kp": 550}
        ],
        7: [
            {"nome": "Direito Tributário", "kp": 500},
            {"nome": "Direito Internacional", "kp": 700}
        ],
        8: [
            {"nome": "Monografia", "kp": 1000}
        ]
    },
    "Arquitetura": {
        1: [
            {"nome": "Desenho Arquitetônico", "kp": 40},
            {"nome": "História da Arquitetura I", "kp": 60}
        ],
        2: [
            {"nome": "Geometria Descritiva", "kp": 80},
            {"nome": "Materiais de Construção", "kp": 120}
        ],
        3: [
            {"nome": "Conforto Ambiental", "kp": 150},
            {"nome": "Topografia", "kp": 200}
        ],
        4: [
            {"nome": "Estruturas", "kp": 200},
            {"nome": "História da Arquitetura II", "kp": 300}
        ],
        5: [
            {"nome": "Projeto Arquitetônico I", "kp": 300},
            {"nome": "Urbanismo", "kp": 400}
        ],
        6: [
            {"nome": "Projeto Arquitetônico II", "kp": 400},
            {"nome": "Paisagismo", "kp": 550}
        ],
        7: [
            {"nome": "Instalações Prediais", "kp": 500},
            {"nome": "Planejamento Urbano", "kp": 700}
        ],
        8: [
            {"nome": "Restauro e Conservação", "kp": 600},
            {"nome": "Arquitetura de Interiores", "kp": 700}
        ],
        9: [
            {"nome": "Projeto Executivo", "kp": 800},
            {"nome": "Gestão de Obras", "kp": 900}
        ],
        10: [
            {"nome": "Trabalho Final de Graduação", "kp": 1000}
        ]
    },
    # Outros cursos podem ser adicionados aqui
}

# Cursos disponíveis
CURSOS_DISPONIVEIS = [
    "Engenharia de Software", "Medicina", "Direito", "Arquitetura", "Ciência da Computação"
]

# Outros parâmetros
FATOR_AUMENTO_CUSTO_SEMESTRE = 1.75
OBJETIVO_SEMESTRES = 8
CUSTO_UPGRADE_LIVROS = 50
BONUS_UPGRADE_LIVROS = 1
CUSTO_GERADOR_GRUPO = 200
BONUS_KPS_GERADOR_GRUPO = 1

# Estados do jogo
TELA_LOGIN = "login"
TELA_JOGO = "jogo"
TELA_MATERIAS = "materias"
TELA_MENU_JOGOS = "menu_jogos"

# Eventos
EVENTO_NENHUM = 0
EVENTO_FESTA = 1
EVENTO_QUIZ = 2