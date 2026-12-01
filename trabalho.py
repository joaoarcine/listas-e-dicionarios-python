# Trabalho de Python
# Listas e Dicionários

alunos = ["João", "Pedro", "Lucas"]

aluno = {
    "nome": "João",
    "idade": 18,
    "curso": "Engenharia Civil"
}

print("Lista de alunos:", alunos)

print("Informações do aluno:")
for chave, valor in aluno.items():
    print(chave, ":", valor)
