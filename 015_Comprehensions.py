quadrados = [x**2 for x in range(11)]
print(f"Quadrados de 0 a 10: {quadrados}")
print(type(quadrados))
print("\n")

pares = [x for x in range(21) if x % 2 == 0]
print(f"Pares de 0 a 20: {pares}")
print(type(pares))
print("\n")

ímpares = [x for x in range(21) if x % 2 != 0]
print(f"Ímpares de 0 a 20: {ímpares}")
print(type(ímpares))
print("\n")

pares_quadrados = {x: x**2 for x in range(21) if x % 2 == 0}
print(f"Pares e seus quadrados de 0 a 20: {pares_quadrados}")
print(type(pares_quadrados))
print("\n")

conjunto_quadrados = {x**2 for x in [1,2,2,2,3,3,4,4,4,4,5,5,6,7,7,7,7]}
print(f"Conjunto de quadrados (sem duplicatas): {conjunto_quadrados}")
print(type(conjunto_quadrados))
print("\n")
