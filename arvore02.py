#Questão 1

# Função que cria o nó da árvore
def criar_no(valor):
    return {
        "valor": valor,
        "esquerda": None,
        "direita": None
    }

# Função para inserir um valor na Arvore
def inserir(arvore, valor):
    
    if arvore is None:
        return criar_no(valor)

    if valor < arvore["valor"]:
        arvore["esquerda"] = inserir(arvore["esquerda"], valor)

    elif valor > arvore["valor"]:
        arvore["direita"] = inserir(arvore["direita"], valor)

    return arvore


arvore = None

valores = [50, 30, 70, 20, 40, 60, 80]

for valor in valores:
    arvore = inserir(arvore, valor)

#
#           50
#         /    \
#       30      70
#      /  \    /  \
#    20   40  60   80
#

#questão 2

# função para buscar um valor na arvore
def buscar(arvore, valor):
    if arvore is None:
        print(f"Valor {valor} não encontrado.")
        return False

    if valor == arvore["valor"]:
        print(f"Valor {valor} encontrado.")
        return True

    if valor < arvore["valor"]:
        return buscar(arvore["esquerda"], valor)

    else:
        return buscar(arvore["direita"], valor)

buscar(arvore,60)


#questão 3

#Função para percorrer a arvore in-order
def in_order(arvore):
    if arvore is not None:
        in_order(arvore["esquerda"])
        print(arvore["valor"], end=" ")
        in_order(arvore["direita"])

print("In-order final:")
in_order(arvore)
print()  

#questão 4

#função para encontrar menor valor
def menor_valor(arvore):
    while arvore["esquerda"] is not None:
        arvore = arvore["esquerda"]
    return arvore

#Função para remover valores
def remover(arvore, valor):
    
    if arvore is None:
        return None

    if valor < arvore["valor"]:
        arvore["esquerda"] = remover(arvore["esquerda"], valor)

    elif valor > arvore["valor"]:
        arvore["direita"] = remover(arvore["direita"], valor)

    else:
        if arvore["esquerda"] is None:
            return arvore["direita"]
        
        if arvore["direita"] is None:
            return arvore["esquerda"]
        
        sucessor = menor_valor(arvore["direita"])
        arvore["valor"] = sucessor["valor"]
        arvore["direita"] = remover(arvore["direita"], sucessor["valor"])

    return arvore

# arvore inicialmente
#           50
#         /    \
#       30      70
#      /  \    /  \
#    20   40  60   80
#

remover(arvore,20)
# Árvore após remover o 20
#
#           50
#         /    \
#       30      70
#         \    /  \
#         40  60   80

remover(arvore,30)
# Árvore após remover o 30
#
#           50
#         /    \
#       40      70
#               / \
#             60   80
#
remover(arvore,70)
# Árvore após remover o 70
#
#           50
#         /    \
#       40      80
#               /
#             60


#questão 5:
#resposta nas anteriores

#desafio

def altura(arvore):
    # Se o nó for vazio, altura é 0
    if arvore is None:
        return 0

    # Calcula a altura da subárvore esquerda
    altura_esquerda = altura(arvore["esquerda"])

    # Calcula a altura da subárvore direita
    altura_direita = altura(arvore["direita"])

    # Retorna a maior altura + 1 (nível do nó atual)
    return max(altura_esquerda, altura_direita) + 1

print("Altura da árvore:", altura(arvore))