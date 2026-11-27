# EX. 2 --------------------------------------------------------------------------------------------------

alunos = []

aluno_aprovado = 0
aluno_reprovado = 0
aluno_acima_media = 0

for _ in range(15):
    nota = randint(0,20)
    alunos.append(nota)
    if nota >= 10:
        aluno_aprovado +=1
    else:
        aluno_reprovado +=1
    if nota >= 16:
        aluno_acima_media +=1

soma= sum(alunos)
aluno_nota_maior=max(alunos)
aluno_nota_menor=min(alunos)
media= soma/len(alunos)

percentagem_aprovacao = (aluno_aprovado / len(alunos)) * 100

print (f"Alunos aprovados:{aluno_aprovado}")
print (f"Alunos reprovados:{aluno_reprovado}")
print (f"Alunos acima da média:{aluno_acima_media}")
print(f"A maior nota: {aluno_nota_maior}")
print(f"A menor nota:{aluno_nota_menor}")
print(f"Média das notas:{round(media,2)}")

print (f"Percentagem de aprovação:{round(percentagem_aprovacao,2)}%")
print("---------------------------------------------------------------------------")

