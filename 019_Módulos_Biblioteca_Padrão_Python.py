# Importa o módulo math, que fornece funções matemáticas prontas.
import math

# Calcula a raiz quadrada de 16 usando a função sqrt do módulo math.
raiz_quadrada = math.sqrt(16)
print(f"A raiz quadrada de 16 é: {raiz_quadrada}.")

# Exibe uma linha em branco para separar os exemplos.
print("\n")

# Importa o módulo random, usado para gerar valores aleatórios.
import random

# Gera um número inteiro aleatório no intervalo entre 1 e 50.
numero_aleatorio = random.randint(1, 50)
print(f"Número aleatório entre 1 e 50: {numero_aleatorio}.")

# Exibe uma linha em branco para separar os exemplos.
print("\n")

# Define uma lista com os nomes de algumas cidades brasileiras.
cidades = ["São Paulo", "Rio de Janeiro", "Belo Horizonte", "Curitiba", "Porto Alegre"]

# Escolhe aleatoriamente um item da lista de cidades.
cidade_aleatoria = random.choice(cidades)
print(f"Cidade aleatória escolhida: {cidade_aleatoria}.")
