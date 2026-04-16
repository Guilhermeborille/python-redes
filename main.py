from escola.aluno import Aluno
from escola.turma import Turma
from escola.disciplina import Disciplina
from repositories.aluno_repository import AlunoRepository
from repositories.turma_repository import TurmaRepository
from repositories.disciplina_repository import disciplinaRepository
from repositories.config_repository import ConfigRepository
import os

aluno_repository = AlunoRepository("banco/alunos.txt")
turma_repository = TurmaRepository("banco/turmas.txt")
disciplina_repository = disciplinaRepository("banco/disciplinas.txt")
config_repository = ConfigRepository()

aluno_repository.iniciar()
turma_repository.iniciar()
disciplina_repository.iniciar()

while True:
    print("1) adicionar aluno")
    print("2) visualizar/editar alunos")
    print("3) adiconar turmas")
    print("4) visualizar/editar turmas")
    print("0) salvar e sair")
    opcao = int(input("Selecione uma opção"))


    match opcao:
        case 1:
            nome = input("nome: ")
            idade = int(input("idade: "))

            aluno = Aluno(nome, idade)

            aluno_repository.adicionar_aluno(aluno)

        case 2:
            os.system('clear') 
            aluno_repository.visualizar_alunos()

            print("\n deseja executar alguma operação com base nesses alunos?")
            print("1) editar")
            print("2) deletar alunos")
            print("0) sair")

            sub_opcao = int(input(">"))

            match sub_opcao:
                
                case 1:
                    print("informe o indice do aluno")
                    indice = int(input(">"))

                    nome = input("Nome: ")
                    idade = int(input("Idade: "))

                    aluno_repository.editar_aluno(nome, idade, indice)

                case 2:
                    print("informe o indice do aluno")
                    indice = int(input(">"))

                    aluno_repository.deletar_aluno(indice)

        case 3:
            curso = input("curso: ")
            ano_entrada = int(input("ano entrada: "))

            turma = Turma(curso, ano_entrada)

            turma_repository.adicionar_turma(turma)
        
        case 4:
            os.system('clear') 
            turma_repository.visualizar_turmas()

            print("\n deseja executar alguma operação com base nesseas turmas?")
            print("1) editar")
            print("2) deletar turma")
            print("3) adicionar discplina")
            print("4) visualizar/editar disciplina")

            sub_opcao = int(input(">"))

            match sub_opcao:
                
                case 1:
                    print("informe o indice da turma")
                    indice = int(input(">"))

                    curso = input("Curso: ")
                    ano_entrada = int(input("Ano de entrada: "))

                    turma_repository.editar_turma(curso, ano_entrada, indice)

                case 2:
                    print("informe o indice da turma")
                    indice = int(input(">"))

                    turma_repository.deletar_turma(indice)

                case 3: 
                    print("informe o indice da turma")
                    indice = int(input(">"))

                    nome = input("nome da disciplina: ")
                    professor = input("professor: ")
                    dia = input("dia da disciplina: ")

                    disciplina = Disciplina(nome, professor, dia, indice)
                    
                    disciplina_repository.adicionar_disciplina(disciplina)

                case 4:
                    print("informe o indice da turma")
                    indice = int(input(">"))

                    disciplina_repository.visualizar_disciplinas(indice)

                    print("\n deseja executar alguma operação com base nesseas disciplinas?")
                    print("1) editar")
                    print("2) deletar disciplina")
                   

                    sub_opcao = int(input(">"))

                    if sub_opcao == 1:

                        indice = int(input("indice disciplina: "))
                        nome = input("nome da disciplina: ")
                        professor = input("professor: ")
                        dia = input("dia da disciplina: ")

                        disciplina_repository.editar_disciplina(nome, professor, dia, indice)

                    elif sub_opcao == 2:

                        indice = int(input("indice disciplina: "))

                        disciplina_repository.deletar_disciplina(indice)

        case 0:
            aluno_repository.salvar()
            turma_repository.salvar()
            disciplina_repository.salvar()
            config_repository.atualizar_id(aluno_repository.ultimo_id, turma_repository.ultimo_id, disciplina_repository.ultimo_id)
            
            break

    os.system('clear') 