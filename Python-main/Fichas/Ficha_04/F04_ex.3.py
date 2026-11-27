# EX. 3 DICIONÁRIOS ANINHADOS --------------------------------------------------------------------------------------------------

biblioteca = {
    "livro1": {
        "titulo": "Python Fluente",
        "autor": "Luciano Ramalho",
        "ano": 2015,
        "disponivel": True
    },
    "livro2": {
        "titulo": "Pense em Python ",
        "autor": "Allen B. Downey",
        "ano": 2012,
        "disponivel": False
    },
    "livro3": {
        "titulo": "Introdução à programação com Python",
        "autor": "Nilo Ney Coutinho Menezes",
        "ano": 2019,
        "disponivel": True
        }
}

for livro in biblioteca.values():
    print(livro["titulo"])


biblioteca["livro4"] = {
        "titulo": "Programação com Python",
        "autor": "Marcelo Amorim",
        "ano": 2019,
        "disponivel": True
        }

print(biblioteca)


biblioteca["livro1"]["disponivel"] = False
print()
print(biblioteca["livro1"])

listaAutor1 = [livro["titulo"] for livro in biblioteca.values() if livro["autor"] == "Luciano Ramalho"]

# for livro in biblioteca.values():
#     if livro["autor"] == "Luciano Ramalho":
#         listaAutor1.append(livro["titulo"])

print(listaAutor1)