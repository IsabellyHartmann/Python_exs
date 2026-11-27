nomes = ["jorge", "alberto", "dinis", "afonso", "ajudante de pedreiro"]
nomes_a = [nome.upper() for nome in nomes if nome.startswith("a")]
print(nomes_a)