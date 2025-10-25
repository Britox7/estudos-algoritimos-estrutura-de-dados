teste = [[10, 20, 30, 40, 50], "1", 20, 90, "teste", 'd', 10]


print("Depois da atribuição de valores ao array:\n ",teste , "\n--------------------------")


for item in teste:
    if type(item) == str:
        print("This item is an str")
    else:
        print("This item is not str")

print("\n--------------------------")

# ----------------------------------------------------- #

tamanho = 10
teste = [None] * tamanho  # Inicializa o array com 10 elementos None

print("Antes da atribuição de valores ao array:\n", teste)

# Loop para verificar e substituir os elementos None
for i in range(len(teste)):
    if teste[i] is None:  # Verifica se o elemento atual é None
        teste[i] = "Novo Valor"  # Atribui um novo valor
        print(f"Índice {i}: Substituído por 'Novo Valor'")

print("\nDepois da atribuição de valores ao array:\n", teste, "\n--------------------------")

# ----------------------------------------------------- #

matriz = [
    [10, 20, 30, 40, 50],
    [60, 70, 80, 90, 100],
    [110, 120, 130, 140, 150]
]

print("Linha selecionada:\n", matriz[0] [0], "\n--------------------------")
