class Disciplina:
    def __init__(self, nome, professor, dia, turma, id=None):
        self.nome = nome
        self.professor = professor
        self.dia = dia
        self.id_turma = turma
        self.id = id
        
    def __str__(self):
        return f"Nome: {self.nome}, Professor: {self.professor}, Dia: {self.dia}, id: {self.id}, id turma: {self.id_turma}"