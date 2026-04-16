from escola.turma import Turma
from repositories.config_repository import ConfigRepository 

class TurmaRepository:
    
    def __init__(self, caminho):
        self.caminho = caminho
        self.turmas = []
        config = ConfigRepository()
        self.ultimo_id = config.ultimo_id_turma


    def iniciar(self):
        with open(self.caminho, "r") as f:
            for linha in f:
                linha_formatada = linha.strip().split(",")
                
                curso = linha_formatada[0]
                ano_entrada = int(linha_formatada[1])
                id = int(linha_formatada[2])


                turma = Turma(curso, ano_entrada, id)

                self.turmas.append(turma)


    def deletar_turma(self, id):
        self.turmas.pop(id)
    
    def editar_turma(self, curso, ano_entrada, id):
        self.turmas[id].curso = curso
        self.turmas[id].ano_entrada = ano_entrada

    def adicionar_turma(self,turma):
        self.ultimo_id = self.ultimo_id + 1
        turma.id = self.ultimo_id

        self.turmas.append(turma)

    def visualizar_turmas(self):
        for i in range(len(self.turmas)):
            print(str(i) + ") " + str(self.turmas[i]))
    

    def salvar(self):
        with open(self.caminho, "w") as f:
            for turma in self.turmas:
                f.write(
                    turma.curso + "," +
                    str(turma.ano_entrada) + "," +
                    str(turma.id) + "\n"
                )

