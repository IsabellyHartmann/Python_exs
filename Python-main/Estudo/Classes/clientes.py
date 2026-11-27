class Cliente:
    # Atributos da classe
    total_clientes = 0
    def __init__(self, nome, peso, altura):
        #Atributos da instância
        self.nome = nome
        self.peso = peso
        self.altura = altura
        Cliente.total_clientes += 1


# Métodos especiais - dunder methods
def __str__(self):
    return f"Nome: {self.nome}, Peso: {self.peso}, Altura: {self.altura}"

def __eq__(self, cl):
    return self.nome == cl.nome

c1 = Cliente("Ana", 61, 1.65)
c2 = Cliente("Maria", 71, 1.74)
c3 = Cliente("Maria", 62, 1.55)


# Método da Classe 
@classmethod
def procurar(cls,cliente_a_pesquisar):
    if cliente_a_pesquisar == "Ana":
        return True
    return False

# print(f"O(A) cliente{c1.nome}, tem {c1.peso}kg e altura de {c1.altura}m")
# print(f"O(A) cliente{c2.nome}, tem {c2.peso}kg e altura de {c2.altura}m")

# print(c1)
# print(c2)

if c1 == c2:
    print("Ok ")
if c2 == c3:
    print("Segundo ok ")

print(f"Total de clientes: {Cliente.total_clientes}")


lista = [c1, c2, c3]
for c in lista:
    if Cliente.procurar(c.nome):
        print(c)


