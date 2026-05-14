# Função que cria o nó da árvore
def criar_no(valor):
    return {
        "valor": valor,
        "esquerda": None,
        "direita": None
    }

# Função para inserir um valor na Arvore
def inserir(no, valor):
    
    if no is None:
        return criar_no(valor)

    if valor < no["valor"]:
        no["esquerda"] = inserir(no["esquerda"], valor)

    elif valor > no["valor"]:
        no["direita"] = inserir(no["direita"], valor)

    return no


arvore = None

valores = [50, 30, 70, 20, 40, 60, 80]

for valor in valores:
    arvore = inserir(arvore, valor)

# função para buscar um valor na arvore
def buscar(no, valor):
    if no is None:
        print(f"Valor {valor} não encontrado.")
        return False

    if valor == no["valor"]:
        print(f"Valor {valor} encontrado.")
        return True

    if valor < no["valor"]:
        return buscar(no["esquerda"], valor)

    else:
        return buscar(no["direita"], valor)

buscar(arvore,10)
buscar(arvore,60)


def menor_valor(no):
    while no["esquerda"] is not None:
        no = no["esquerda"]
    return no


def remover(no, valor):
    
    if no is None:
        return None

    
    if valor < no["valor"]:
        no["esquerda"] = remover(no["esquerda"], valor)

    
    elif valor > no["valor"]:
        no["direita"] = remover(no["direita"], valor)

    
    else:

        if no["esquerda"] is None:
            return no["direita"]

        
        if no["direita"] is None:
            return no["esquerda"]

    
        sucessor = menor_valor(no["direita"])
        no["valor"] = sucessor["valor"]
        no["direita"] = remover(no["direita"], sucessor["valor"])

    return no

remover(arvore,30)

if not buscar(arvore, 30):
    print("Valor 30 removido com sucesso!")
else:
    print("Erro ao remover o valor 30.")


def in_order(no):
    if no is not None:
        in_order(no["esquerda"])
        print(no["valor"], end=" ")
        in_order(no["direita"])

print("In-order final:")
in_order(arvore)
print()       