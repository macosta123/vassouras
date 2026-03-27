# /home/victor/Área de Trabalho/Vassouras/jogador.py
class Jogador:
    def __init__(self, nome, idade, curso):
        self.nome = nome
        self.idade = idade
        self.curso = curso
        self.pontos_de_conhecimento = 100000 # Usado para matérias, upgrades e eventos
        self.kp_por_clique = 1
        self.kp_por_segundo_total = 0

        self.semestre_atual = 1
        self.kp_para_proximo_semestre = 1000 # Custo inicial
        self.graduado = False

        # Rastreamento de upgrades e geradores (pode ser expandido)
        self.nivel_upgrade_livros = 0
        self.quantidade_gerador_grupo = 0

        self.cliques_estudar = 0
        self.materias_concluidas = {}

    def clicar_estudar(self):
        self.pontos_de_conhecimento += self.kp_por_clique
        self.cliques_estudar += 1

    def comprar_upgrade_livros(self, custo_upgrade, bonus_upgrade):
        if self.pontos_de_conhecimento >= custo_upgrade:
            self.pontos_de_conhecimento -= custo_upgrade
            self.kp_por_clique += bonus_upgrade
            self.nivel_upgrade_livros += 1
            return True # Compra bem-sucedida
        return False # Falha na compra

    def comprar_gerador_grupo(self, custo_gerador, bonus_kps_gerador):
        if self.pontos_de_conhecimento >= custo_gerador:
            self.pontos_de_conhecimento -= custo_gerador
            self.kp_por_segundo_total += bonus_kps_gerador
            self.quantidade_gerador_grupo += 1
            return True
        return False

    def avancar_semestre(self, objetivo_semestres, fator_aumento_custo):
        if not self.graduado and self.semestre_atual <= objetivo_semestres and \
           self.pontos_de_conhecimento >= self.kp_para_proximo_semestre:
            self.pontos_de_conhecimento -= self.kp_para_proximo_semestre
            self.semestre_atual += 1
            if self.semestre_atual > objetivo_semestres:
                self.graduado = True
            else:
                self.kp_para_proximo_semestre = int(self.kp_para_proximo_semestre * fator_aumento_custo)
            return True
        return False

    def atualizar_kp_automatico(self, delta_tempo):
        if not self.graduado:
            self.pontos_de_conhecimento += self.kp_por_segundo_total * delta_tempo

    def get_kp_display(self):
        return int(self.pontos_de_conhecimento)

    def get_kps_display(self):
        return f"{self.kp_por_segundo_total:.1f}"

    def comprar_materia(self, semestre, materia):
        """
        Tenta comprar/concluir uma matéria. Retorna True se sucesso, False se não tem KP suficiente ou já concluída.
        """
        if semestre not in self.materias_concluidas:
            self.materias_concluidas[semestre] = set()
        if materia["nome"] in self.materias_concluidas[semestre]:
            return False  # Já concluída
        if self.pontos_de_conhecimento >= materia["kp"]:
            self.pontos_de_conhecimento -= materia["kp"]
            self.materias_concluidas[semestre].add(materia["nome"])
            return True
        return False

