class Aluno:
    def __init__(self, nome, idade,turma_id = None ,id = None):
        self.nome = nome
        self.idade = idade
        self.turma_id = -1
        self.id = id 

    def __str__(self):
        
        return f"Nome: {self.nome}, Idade: {self.idade}, id: {self.id}, id da turma: {self.turma_id}"
    
    
