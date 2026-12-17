# Soma quaisquer números recebidos como argumentos posicionais.
def somarNumeros(*args):
    total = 0

    for i in args:
        total += i
    return total


# Parte 1: recebe números separados e calcula a soma.
while True:
    try:
        quantidade = int(input("Quantos números você deseja somar: "))
        break
    except ValueError:
        print("Digite uma quantidade de número válido para a soma.")
        print("\n")


numeros = []


for i in range(quantidade):
    while True:
        try:
            numero = float((input(f"Digite o {i + 1}º número: ")).replace(",", "."))
            numeros.append(numero)
            break
        except ValueError:
            print("Digite um número válido.")

resultado = somarNumeros(*numeros)
print(f"A soma dos números é: {resultado}")

print("\n")


# Parte 2: usa argumentos nomeados para exibir chave e valor.
def argumentosVariados(**kwargs):
    for chave, valor in kwargs.items():
        print(f"{chave}: {valor}")


def solicitar_quantidade(pergunta, minimo=0):
    # Mantém a pergunta até receber um inteiro dentro do limite informado.
    while True:
        try:
            quantidade = int(input(pergunta))
            if quantidade < minimo:
                print(f"Digite uma quantidade igual ou maior que {minimo}.")
                continue
            return quantidade
        except ValueError:
            print("Digite uma quantidade inteira válida.")


def perguntar_sim_nao(pergunta):
    # Aceita respostas positivas e negativas em suas formas abreviadas.
    while True:
        resposta = input(pergunta).strip().lower()
        if resposta in ("s", "sim", "yes", "y"):
            return True
        if resposta in ("n", "não", "nao", "no"):
            return False
        print("Responda com sim ou não.")


def criar_dicionario(numero_dicionario, dicionarios):
    # Valida o nome antes de coletar as chaves e os valores do dicionário.
    while True:
        nome = input(
            f"Digite um nome para o {numero_dicionario}º dicionário: "
        ).strip()
        if not nome:
            print("O nome do dicionário não pode ficar vazio.")
        elif nome in dicionarios:
            print("Já existe um dicionário com esse nome.")
        else:
            break

    quantidade_itens = solicitar_quantidade(
        f"Quantos itens deseja inserir no dicionário '{nome}'? "
    )
    dicionario = {}

    for i in range(quantidade_itens):
        chave = input(f"Digite a chave do item {i + 1}: ")
        valor = input(f"Digite o valor do item {i + 1}: ")
        dicionario[chave] = valor

    while not perguntar_sim_nao(
        f"Todos os itens do dicionário '{nome}' foram informados? (s/n): "
    ):
        chave = input("Digite a chave do item que faltou: ")
        valor = input("Digite o valor do item que faltou: ")
        dicionario[chave] = valor

    return nome, dicionario


def exibir_dicionarios(dicionarios):
    # Percorre cada dicionário e mostra suas informações de forma organizada.
    print("\nDicionários informados:")
    for nome, dicionario in dicionarios.items():
        print(f"\nDicionário '{nome}':")
        if dicionario:
            argumentosVariados(**dicionario)
        else:
            print("(vazio)")


def revisar_omissoes(dicionarios):
    # Permite incluir itens esquecidos em qualquer dicionário já criado.
    while perguntar_sim_nao("\nFicou algum item de fora? (s/n): "):
        while True:
            nome_dicionario = input(
                "Em qual dicionário deseja inserir o item? "
                f"({', '.join(dicionarios.keys())}): "
            ).strip()
            if nome_dicionario in dicionarios:
                break
            print("Digite o nome de um dos dicionários exibidos.")

        chave = input("Digite a chave que deseja informar: ")
        valor = input("Digite o valor que deseja informar: ")
        dicionarios[nome_dicionario][chave] = valor


# Parte 3: cria os dicionários iniciais e controla novas inclusões.
quantidade_dicionarios = solicitar_quantidade(
    "Quantos dicionários deseja criar? ", minimo=0
)
dicionarios = {}

for numero in range(1, quantidade_dicionarios + 1):
    nome, dicionario = criar_dicionario(numero, dicionarios)
    dicionarios[nome] = dicionario

while True:
    if dicionarios:
        exibir_dicionarios(dicionarios)
        revisar_omissoes(dicionarios)
        exibir_dicionarios(dicionarios)
    else:
        print("\nNenhum dicionário foi criado.")

    finalizar = False
    while True:
        if perguntar_sim_nao("\nDeseja criar outro dicionário? (s/n): "):
            break
        if perguntar_sim_nao("\nTem certeza de que deseja finalizar? (s/n): "):
            finalizar = True
            break
        print("Tudo bem, vamos continuar com a criação dos dicionários.")

    if finalizar:
        break

    nome, dicionario = criar_dicionario(len(dicionarios) + 1, dicionarios)
    dicionarios[nome] = dicionario
