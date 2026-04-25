alunos = [
    {"nome": "Ana", "nota": 8.5},
    {"nome": "Carlos", "nota": 4.0},
    {"nome": "Maria", "nota": 6.0},
    {"nome": "João", "nota": 9.2},
    {"nome": "Fábio", "nota": 7},
]

for aluno in alunos:
    nome = aluno["nome"]
    nota = aluno["nota"]

    if nota >= 7:
        situacao = "Aprovado"
    elif nota >= 5:
        situacao = "Recuperação"
    else:
        situacao = "Reprovado"

    print(f"{nome}: {nota} → {situacao}")

    total = 0 

    for aluno in alunos:
        total += aluno["nota"]

    media = total / len(alunos)
print(f"---\nMédia da turma: {media:.1f}")