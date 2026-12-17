# Funções lambda são funções curtas, definidas sem usar def.
dobro = lambda x: x * 2
triplo = lambda x: x * 3

print(f" O dobro de 5 é {dobro(5)}.")
print(f" O triplo de 5 é {triplo(5)}.")

print("\n")

numeros = [1, 2, 3, 4, 5]

# map aplica a função lambda a cada número da lista.
quadrados = list(map(lambda x: x**2, numeros))
print(f"Os quadrados dos números de 1 a 5 são: {quadrados}.")

# filter mantém apenas os valores que atendem à condição da lambda.
quadrados_pares = list(filter(lambda x: x % 2 == 0, quadrados))
print(f"Os quadrados pares dos números de 1 a 5 são: {quadrados_pares}.")