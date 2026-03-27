import pygame
# quiz.py
# Perguntas e estrutura do quiz para o jogo Univassouras

# Organize questions by graduation courses
QUIZZES_GRADUACAO = {
    'Engenharia': [
        {
            'pergunta': 'Qual é a unidade de medida de\nresistência elétrica?',
            'opcoes': ['Ohm', 'Watt', 'Ampere', 'Volt'],
            'correta': 0
        },
        {
            'pergunta': 'Qual é a fórmula da segunda\nlei de Newton?',
            'opcoes': ['F = ma', 'E = mc^2', 'P = mv', 'V = IR'],
            'correta': 0
        },
        {
            'pergunta': 'Qual é o principal material\nusado em circuitos elétricos?',
            'opcoes': ['Cobre', 'Plástico', 'Madeira', 'Vidro'],
            'correta': 0
        },
        {
            'pergunta': 'Qual é a unidade de medida\nde potência elétrica?',
            'opcoes': ['Watt', 'Ohm', 'Ampere', 'Volt'],
            'correta': 0
        },
        {
            'pergunta': 'Qual é o nome do processo\nde conversão de energia\nmecânica em elétrica?',
            'opcoes': ['Gerador', 'Transformador', 'Motor', 'Conversor'],
            'correta': 0
        },
        {
            'pergunta': 'Qual é a fórmula da\nenergia cinética?',
            'opcoes': ['E = mv^2/2', 'E = mc^2', 'E = mgh', 'E = Fd'],
            'correta': 0
        },
        {
            'pergunta': 'Qual é o nome do dispositivo\nque armazena energia elétrica?',
            'opcoes': ['Capacitor', 'Resistor', 'Indutor', 'Transformador'],
            'correta': 0
        },
        {
            'pergunta': 'Qual é a unidade de medida\nde corrente elétrica?',
            'opcoes': ['Ampere', 'Ohm', 'Watt', 'Volt'],
            'correta': 0
        },
        {
            'pergunta': 'Qual é o nome do dispositivo\nque converte energia elétrica\nem luz?',
            'opcoes': ['Lâmpada', 'Motor', 'Transformador', 'Gerador'],
            'correta': 0
        },
        {
            'pergunta': 'Qual é o nome do processo\nde transmissão de calor\npor contato direto?',
            'opcoes': ['Condução', 'Convecção', 'Radiação', 'Evaporação'],
            'correta': 0
        }
    ],
    'Medicina': [
        {
            'pergunta': 'Qual é o maior órgão\ndo corpo humano?',
            'opcoes': ['Coração', 'Fígado', 'Pele', 'Pulmão'],
            'correta': 2
        },
        {
            'pergunta': 'Qual é o nome do osso\nda coxa?',
            'opcoes': ['Fêmur', 'Tíbia', 'Rádio', 'Ulna'],
            'correta': 0
        },
        {
            'pergunta': 'Qual é o nome do processo\nde divisão celular?',
            'opcoes': ['Mitose', 'Meiose', 'Citocinese', 'Fissão'],
            'correta': 0
        },
        {
            'pergunta': 'Qual é o nome do sistema\nresponsável pela circulação\nsanguínea?',
            'opcoes': ['Cardiovascular', 'Respiratório', 'Digestivo', 'Nervoso'],
            'correta': 0
        },
        {
            'pergunta': 'Qual é o nome do hormônio\nresponsável pelo controle\ndo açúcar no sangue?',
            'opcoes': ['Insulina', 'Adrenalina', 'Testosterona', 'Estrogênio'],
            'correta': 0
        },
        {
            'pergunta': 'Qual é o nome do processo\nde respiração celular?',
            'opcoes': ['Glicólise', 'Fotossíntese', 'Fermentação', 'Oxidação'],
            'correta': 0
        },
        {
            'pergunta': 'Qual é o nome do sistema\nresponsável pela defesa\ndo corpo?',
            'opcoes': ['Imunológico', 'Digestivo', 'Respiratório', 'Nervoso'],
            'correta': 0
        },
        {
            'pergunta': 'Qual é o nome do líquido\nque transporta nutrientes\nno corpo?',
            'opcoes': ['Sangue', 'Plasma', 'Linfa', 'Urina'],
            'correta': 0
        },
        {
            'pergunta': 'Qual é o nome do processo\nde eliminação de resíduos\npelo corpo?',
            'opcoes': ['Excreção', 'Digestão', 'Absorção', 'Filtração'],
            'correta': 0
        },
        {
            'pergunta': 'Qual é o nome do sistema\nresponsável pelo controle\ndas funções corporais?',
            'opcoes': ['Nervoso', 'Digestivo', 'Respiratório', 'Cardiovascular'],
            'correta': 0
        }
    ],
    'Direito': [
        {
            'pergunta': 'Qual é a principal função\ndo Supremo Tribunal Federal?',
            'opcoes': ['Criar leis', 'Julgar casos federais', 'Interpretar a Constituição', 'Defender o presidente'],
            'correta': 2
        },
        {
            'pergunta': 'Qual é o princípio da\npresunção de inocência?',
            'opcoes': ['Todos são culpados até que se prove o contrário', 'Todos são inocentes até que se prove o contrário', 'A culpa é presumida', 'A inocência é presumida'],
            'correta': 1
        },
        {
            'pergunta': 'Qual é o nome do código\nque regula as relações civis?',
            'opcoes': ['Código Civil', 'Código Penal', 'Código Tributário', 'Código Comercial'],
            'correta': 0
        },
        {
            'pergunta': 'Qual é o nome do princípio\nque garante a igualdade\nperante a lei?',
            'opcoes': ['Princípio da Igualdade', 'Princípio da Legalidade', 'Princípio da Justiça', 'Princípio da Equidade'],
            'correta': 0
        },
        {
            'pergunta': 'Qual é o nome do processo\nde resolução de conflitos\nfora do tribunal?',
            'opcoes': ['Mediação', 'Arbitragem', 'Conciliação', 'Negociação'],
            'correta': 0
        },
        {
            'pergunta': 'Qual é o nome do direito\nque protege a propriedade\nintelectual?',
            'opcoes': ['Direito Autoral', 'Direito Penal', 'Direito Civil', 'Direito Comercial'],
            'correta': 0
        },
        {
            'pergunta': 'Qual é o nome do princípio\nque garante a liberdade\nde expressão?',
            'opcoes': ['Princípio da Liberdade', 'Princípio da Igualdade', 'Princípio da Justiça', 'Princípio da Equidade'],
            'correta': 0
        },
        {
            'pergunta': 'Qual é o nome do processo\nde criação de leis?',
            'opcoes': ['Legislação', 'Jurisdição', 'Adjudicação', 'Arbitragem'],
            'correta': 0
        },
        {
            'pergunta': 'Qual é o nome do direito\nque protege os consumidores?',
            'opcoes': ['Direito do Consumidor', 'Direito Penal', 'Direito Civil', 'Direito Comercial'],
            'correta': 0
        },
        {
            'pergunta': 'Qual é o nome do princípio\nque garante a proteção\ncontra discriminação?',
            'opcoes': ['Princípio da Igualdade', 'Princípio da Legalidade', 'Princípio da Justiça', 'Princípio da Equidade'],
            'correta': 0
        }
    ],
    'T.I': [
        {
            'pergunta': 'Qual é o comando para\ncriar um novo repositório\nno Git?',
            'opcoes': ['git init', 'git start', 'git new', 'git create'],
            'correta': 0
        },
        {
            'pergunta': 'Qual é o significado\nde HTTP?',
            'opcoes': ['HyperText Transfer Protocol', 'HyperText Transmission Protocol', 'HyperText Translate Protocol', 'HyperText Transport Protocol'],
            'correta': 0
        },
        {
            'pergunta': 'Qual é o nome do protocolo\nusado para enviar e-mails?',
            'opcoes': ['SMTP', 'HTTP', 'FTP', 'IMAP'],
            'correta': 0
        },
        {
            'pergunta': 'Qual é o nome do sistema\noperacional baseado em Linux?',
            'opcoes': ['Ubuntu', 'Windows', 'MacOS', 'Android'],
            'correta': 0
        },
        {
            'pergunta': 'Qual é o nome do processo\nde desenvolvimento\nde software?',
            'opcoes': ['Programação', 'Codificação', 'Desenvolvimento', 'Engenharia de Software'],
            'correta': 3
        },
        {
            'pergunta': 'Qual é o nome do processo\nde teste de software?',
            'opcoes': ['Teste de Unidade', 'Teste de Integração', 'Teste de Sistema', 'Teste de Aceitação'],
            'correta': 0
        },
        {
            'pergunta': 'Qual é o nome do processo\nde gerenciamento\nde projetos?',
            'opcoes': ['Scrum', 'Kanban', 'Agile', 'Waterfall'],
            'correta': 0
        },
        {
            'pergunta': 'Qual é o nome do processo\nde controle de versão?',
            'opcoes': ['Git', 'SVN', 'Mercurial', 'CVS'],
            'correta': 0
        },
        {
            'pergunta': 'Qual é o nome do processo\nde análise de dados?',
            'opcoes': ['Data Mining', 'Data Analysis', 'Data Science', 'Data Engineering'],
            'correta': 0
        },
        {
            'pergunta': 'Qual é o nome do processo\nde desenvolvimento\nde aplicativos móveis?',
            'opcoes': ['Desenvolvimento de Aplicativos', 'Desenvolvimento de Software', 'Desenvolvimento de Sistemas', 'Desenvolvimento de Web'],
            'correta': 0
        }
    ],
    'Arquitetura': [
        {
            'pergunta': 'Qual é o nome do estilo\narquitetônico que utiliza\ncolunas gregas?',
            'opcoes': ['Dórico', 'Jônico', 'Coríntio', 'Todos os anteriores'],
            'correta': 3
        },
        {
            'pergunta': 'Qual é o principal material\nusado na construção de\ncatedrais góticas?',
            'opcoes': ['Madeira', 'Pedra', 'Vidro', 'Metal'],
            'correta': 1
        },
        {
            'pergunta': 'Qual é o nome do arquiteto\nbrasileiro conhecido por\nprojetar Brasília?',
            'opcoes': ['Oscar Niemeyer', 'Lúcio Costa', 'Paulo Mendes da Rocha', 'Roberto Burle Marx'],
            'correta': 0
        },
        {
            'pergunta': 'Qual é o nome do estilo\narquitetônico que enfatiza\nformas geométricas simples?',
            'opcoes': ['Modernismo', 'Barroco', 'Neoclássico', 'Art Déco'],
            'correta': 0
        },
        {
            'pergunta': 'Qual é o nome do processo\nque envolve o planejamento\nde espaços internos?',
            'opcoes': ['Design de Interiores', 'Urbanismo', 'Paisagismo', 'Engenharia Civil'],
            'correta': 0
        },
        {
            'pergunta': 'Qual é o nome do estilo\narquitetônico que utiliza\narcos e abóbadas?',
            'opcoes': ['Românico', 'Gótico', 'Renascentista', 'Barroco'],
            'correta': 0
        },
        {
            'pergunta': 'Qual é o nome do famoso\nmonumento arquitetônico\nlocalizado na Índia?',
            'opcoes': ['Taj Mahal', 'Coliseu', 'Pirâmides de Gizé', 'Muralha da China'],
            'correta': 0
        },
        {
            'pergunta': 'Qual é o nome do estilo\narquitetônico que utiliza\nformas orgânicas?',
            'opcoes': ['Modernismo', 'Barroco', 'Neoclássico', 'Art Nouveau'],
            'correta': 3
        },
        {
            'pergunta': 'Qual é o nome do processo\nque envolve a criação de\nmodelos tridimensionais?',
            'opcoes': ['Maquete', 'Planta Baixa', 'Renderização', 'Desenho Técnico'],
            'correta': 0
        },
        {
            'pergunta': 'Qual é o nome do famoso\nmonumento arquitetônico\nlocalizado na França?',
            'opcoes': ['Torre Eiffel', 'Big Ben', 'Estátua da Liberdade', 'Coliseu'],
            'correta': 0
        }
    ]
}

# Update quiz logic to filter questions by graduation
# QUIZZES will now be dynamically fetched based on jogador_atual.curso during runtime

def desenhar_quiz(tela, fonte_botao, fonte_upgrade, BRANCO, quiz_pergunta, quiz_resposta, quiz_feedback, LARGURA_TELA, ALTURA_TELA):
    """Desenha a interface do quiz na tela."""
    # Fundo escurecido
    overlay = pygame.Surface((LARGURA_TELA, ALTURA_TELA), pygame.SRCALPHA)
    overlay.fill((0,0,0,180))
    tela.blit(overlay, (0,0))
    # Caixa do quiz
    largura_quiz = 500
    altura_quiz = 400
    x_quiz = (LARGURA_TELA - largura_quiz)//2
    y_quiz = (ALTURA_TELA - altura_quiz)//2
    pygame.draw.rect(tela, (240,240,255), (x_quiz, y_quiz, largura_quiz, altura_quiz), border_radius=16)
    pygame.draw.rect(tela, (80,80,200), (x_quiz, y_quiz, largura_quiz, altura_quiz), 4, border_radius=16)
    # Pergunta (agora suporta múltiplas linhas)
    linhas_pergunta = quiz_pergunta['pergunta'].split('\n')
    for idx, linha in enumerate(linhas_pergunta):
        texto_pergunta = fonte_botao.render(linha, True, (30,30,80))
        tela.blit(texto_pergunta, (x_quiz+30, y_quiz+30 + idx*38))
    # Opções (mais para baixo na box)
    altura_pergunta = 30 + len(linhas_pergunta)*38
    espacamento_opcoes = 50
    y_opcoes_inicio = y_quiz + altura_pergunta + 30  # 30px abaixo da última linha da pergunta
    rects_opcoes = []
    for i, opcao in enumerate(quiz_pergunta['opcoes']):
        cor = (80,180,80) if quiz_resposta == i and i == quiz_pergunta['correta'] else (200,80,80) if quiz_resposta == i and i != quiz_pergunta['correta'] else (60,60,180)
        rect_opcao = pygame.Rect(x_quiz+40, y_opcoes_inicio + i*espacamento_opcoes, 420, 40)
        pygame.draw.rect(tela, cor, rect_opcao, border_radius=8)
        texto_opcao = fonte_upgrade.render(opcao, True, BRANCO)
        tela.blit(texto_opcao, (rect_opcao.x+16, rect_opcao.y+8))
        rects_opcoes.append(rect_opcao)
    # Feedback
    if quiz_feedback:
        texto_fb = fonte_upgrade.render(quiz_feedback, True, (255,220,0))
        tela.blit(texto_fb, (x_quiz+30, y_quiz+altura_quiz-50))
    return rects_opcoes

def tratar_eventos_quiz(evento, rects_opcoes, quiz_pergunta, quiz_resposta, jogador_atual):
    """Trata eventos de clique nas opções do quiz. Retorna novo estado do quiz."""
    resposta = quiz_resposta
    feedback = ''
    feedback_timer = None
    pontos_ganhos = 0
    if evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
        for i, rect_opcao in enumerate(rects_opcoes):
            if rect_opcao.collidepoint(evento.pos):
                resposta = i
                if i == quiz_pergunta['correta']:
                    feedback = 'Correto! +200 KP'
                    pontos_ganhos = 200
                    if jogador_atual:
                        jogador_atual.pontos_de_conhecimento += 200
                else:
                    feedback = 'Errado!'
                feedback_timer = pygame.time.get_ticks()
                break
    return {
        'quiz_resposta': resposta,
        'quiz_feedback': feedback,
        'quiz_feedback_timer': feedback_timer,
        'pontos_ganhos': pontos_ganhos
    }

# Add a helper function to fetch quizzes dynamically
def get_quizzes_by_course(course):
    return QUIZZES_GRADUACAO.get(course, [])
