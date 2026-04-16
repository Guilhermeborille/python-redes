from escola.aluno import Aluno
from repositories.config_repository import ConfigRepository

class AlunoRepository:
    
    def __init__(self, caminho):
        self.caminho = caminho
        self.alunos = []
        config = ConfigRepository()
        self.ultimo_id = config.ultimo_id_aluno


    def iniciar(self):
        with open(self.caminho, "r") as f:
            for linha in f:
                linha_formatada = linha.strip().split(",")
                
                nome = linha_formatada[0]
                idade = int(linha_formatada[1])
                id = int(linha_formatada[2])
                id_turma = int(linha_formatada[3])

                aluno = Aluno(nome, idade, id_turma, id)
                self.alunos.append(aluno)


    def deletar_aluno(self, id):
        self.alunos.pop(id)
    
    def editar_aluno(self, nome, idade, id):
        self.alunos[id].nome = nome
        self.alunos[id].idade = idade

    def adicionar_aluno(self,aluno):
        self.ultimo_id = self.ultimo_id + 1
        aluno.id = self.ultimo_id

        self.alunos.append(aluno)

    def visualizar_alunos(self):
        for i in range(len(self.alunos)):
            print(str(i) + ") " + str(self.alunos[i]))
    

    def salvar(self):
        with open(self.caminho, "w") as f:
            for aluno in self.alunos:
                f.write(
                    aluno.nome + "," +
                    str(aluno.idade) + "," +
                    str(aluno.id) + "," +
                    str(aluno.turma_id) + "\n"
                )

        



        