# EX. 1 DICIONÁRIO --------------------------------------------------------------------------------------------------
# CRIAÇÃO E MANIPULAÇÃO BÁSICA

aluno= {
    "nome": "Ana Silva",
    "idade": 17, 
    "cidade":"Famalicao",
    "disciplinas":["Matematica", "Física", "Informática"],
    "notas":{"Matematica":18, "Física":17, "Informática":19}
}

aluno["disciplinas"].append("Português")
aluno["notas"]["Português"]= 16
aluno["idade"]= 18
print(aluno)

for disciplina, nota in aluno["notas"].items():
    print(f"Na disciplina de {disciplina} a nota foi de {nota}")


media_idade_alunos = 0.0

for notas in aluno.values():
   nome_aluno = aluno["nome"]
   notas_aluno = []
   for nota in aluno["notas"].values():
       notas_aluno.append(nota)
   media = round(sum(notas_aluno)/len(notas_aluno),2)
   print (f"Aluna {nome_aluno} teve média de {media} valores")

   