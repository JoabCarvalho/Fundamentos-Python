# Define uma função que recebe uma quantidade variável de argumentos posicionais.
def somarNumeros(*args):
    total = 0

    # Percorre todos os números recebidos e acumula a soma.
    for i in args:
        total += i
    return total


# Solicita ao usuário a quantidade de números que deseja somar.
while True:
    try:
        quantidade = int(input("Quantos números você deseja somar: "))
        break
    except ValueError:
        print("Digite uma quantidade de número válido para a soma.") 
        print("\n")


# Lista que armazenará os números informados pelo usuário.
numeros = []


# Repete a leitura até receber todos os números informados.
for i in range(quantidade):
    while True:
        try:
            # Substitui vírgula por ponto para aceitar números decimais brasileiros.
            numero = float((input(f"Digite o {i + 1}º número: ")).replace(",", "."))
            numeros.append(numero)
            break
        except ValueError:
            print("Digite um número válido.")

# Desempacota os itens da lista para enviá-los como argumentos separados à função.
resultado = somarNumeros(*numeros)
print(f"A soma dos números é: {resultado}")
