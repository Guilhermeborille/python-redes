from escola.disciplina import Disciplina
from repositories.config_repository import ConfigRepository 

class disciplinaRepository:
    
    def __init__(self, caminho):
        self.caminho = caminho
        self.disciplinas = []
        config = ConfigRepository()
        self.ultimo_id = config.ultimo_id_disciplina


    def iniciar(self):
        with open(self.caminho, "r") as f:
            for linha in f:
                linha_formatada = linha.strip().split(",")
                
                nome = linha_formatada[0]
                professor = linha_formatada[1]
                dia = linha_formatada[2]
                id = int(linha_formatada[3])
                id_turma = int(linha_formatada[4])


                disciplina = Disciplina(nome, professor, dia, id_turma,id)

                self.disciplinas.append(disciplina)


    def deletar_disciplina(self, id):
        self.disciplinas.pop(id)
    
    def editar_disciplina(self, nome, professor, dia, id):
        self.disciplinas[id].nome = nome
        self.disciplinas[id].professor = professor
        self.disciplinas[id].dia = dia

    def adicionar_disciplina(self,disciplina):
        self.ultimo_id = self.ultimo_id + 1
        disciplina.id = self.ultimo_id

        self.disciplinas.append(disciplina)

    def visualizar_disciplinas(self, id_turma):
        for i in range(len(self.disciplinas)):
            if self.disciplinas[i].id_turma == id_turma:
                print(str(i) + ") " + str(self.disciplinas[i]))
    

    def salvar(self):
        with open(self.caminho, "w") as f:
            for disciplina in self.disciplinas:
                f.write(
                    disciplina.nome + "," +
                    disciplina.professor + "," +
                    disciplina.dia + ","+
                    str(disciplina.id) + "," +
                    str(disciplina.id_turma) + "\n"
                )

