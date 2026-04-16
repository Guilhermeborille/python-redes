from pathlib import Path

class ConfigRepository:

    def __init__(self):
        base_dir = Path(__file__).resolve().parent.parent
        self.caminho = base_dir / "banco" / "config.txt"
        f = open(self.caminho, "r")
        linha = f.read()
        linha_formatada = linha.strip().split(",")
        self.ultimo_id_aluno = int(linha_formatada[1])
        self.ultimo_id_turma = int(linha_formatada[3])
        self.ultimo_id_disciplina = int(linha_formatada[5])

    def atualizar_id(self, id_aluno, id_turma, id_disciplina):
        with open(self.caminho, "w") as f:
            f.write("aluno_ultimo_id," + str(id_aluno) + ",turma_ultimo_id,"+ str(id_turma)+",disciplinas_ultimo_id," + str(id_disciplina))