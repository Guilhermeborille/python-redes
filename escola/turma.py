class Turma:

    def __init__(self, curso, anoEntrada, id = None):
        self.curso = curso
        self.ano_entrada = anoEntrada
        self.id = id

    def __str__(self):
        return f"Curso: {self.curso}, Ano: {self.ano_entrada}, Id: {self.id}"

