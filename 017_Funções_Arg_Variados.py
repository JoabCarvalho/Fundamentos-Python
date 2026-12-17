# Soma os valores recebidos como argumentos posicionais.
def somarNumeros(*args):
    total = 0

    for i in args:
        total += i
    return total


# Solicita uma quantidade válida de números antes de iniciar a leitura.
while True:  # Repete a pergunta caso a conversão para inteiro falhe.
    try:  # Tenta converter a resposta digitada para um número inteiro.
        quantidade = int(input("Quantos números você deseja somar: "))  # Lê a quantidade de números.
        break  # Encerra o laço quando a quantidade for válida.
    except ValueError:  # Trata respostas que não podem ser convertidas para inteiro.
        print("Digite uma quantidade de número válido para a soma.")  # Informa o formato esperado.
        print("\n")  # Separa visualmente a nova tentativa.


# Cria a lista que armazenará os números informados pelo usuário.
numeros = []  # A lista será preenchida dentro do laço seguinte.


# Lê a quantidade de números solicitada, validando cada entrada individualmente.
for i in range(quantidade):  # Executa uma iteração para cada número pedido.
    while True:  # Permite corrigir uma entrada inválida sem perder a posição atual.
        try:  # Tenta converter o texto digitado para um número decimal.
            numero = float((input(f"Digite o {i + 1}º número: ")).replace(",", "."))  # Aceita vírgula ou ponto decimal.
            numeros.append(numero)  # Guarda o número convertido na lista.
            break  # Avança para a próxima posição após uma entrada válida.
        except ValueError:  # Trata textos que não representam números.
            print("Digite um número válido.")  # Solicita que a entrada seja corrigida.

# O * desempacota a lista para passar cada número como argumento posicional.
resultado = somarNumeros(*numeros)  # Chama somarNumeros e guarda o valor retornado.
print(f"A soma dos números é: {resultado}")  # Exibe o resultado devolvido pela função.

print("\n")

# Exibe os pares chave e valor recebidos como argumentos nomeados.
def argumentosVariados(**kwargs):
    for chave, valor in kwargs.items():
        print(f"{chave}: {valor}")


# Solicita uma quantidade inteira dentro do limite permitido.
def solicitar_quantidade(pergunta, minimo=0):
    while True:
        try:
            quantidade = int(input(pergunta))
            if quantidade < minimo:
                print(f"Digite uma quantidade igual ou maior que {minimo}.")
                continue
            return quantidade
        except ValueError:
            print("Digite uma quantidade inteira válida.")


# Lê e valida uma resposta afirmativa ou negativa.
def perguntar_sim_nao(pergunta):
    while True:
        resposta = input(pergunta).strip().lower()
        if resposta in ("s", "sim", "yes", "y"):
            return True
        if resposta in ("n", "não", "nao", "no"):
            return False
        print("Responda com sim ou não.")


# Cria um dicionário nomeado e retorna seu nome e conteúdo.
def criar_dicionario(numero_dicionario, dicionarios):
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


# Exibe os dicionários e seus itens.
def exibir_dicionarios(dicionarios):
    print("\nDicionários informados:")
    for nome, dicionario in dicionarios.items():
        print(f"\nDicionário '{nome}':")
        if dicionario:
            argumentosVariados(**dicionario)
        else:
            print("(vazio)")


# Permite adicionar itens esquecidos ao dicionário escolhido.
def revisar_omissoes(dicionarios):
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


# A chamada a solicitar_quantidade garante uma quantidade inicial inteira não negativa.
quantidade_dicionarios = solicitar_quantidade(  # O resultado define quantas vezes criar_dicionario será chamada.
    "Quantos dicionários deseja criar? ", minimo=0
)
dicionarios = {}  # Associa cada nome informado ao conteúdo do respectivo dicionário.

# Cria a quantidade inicial solicitada e guarda cada resultado devolvido pela função.
for numero in range(1, quantidade_dicionarios + 1):  # Gera posições começando em 1 para os prompts.
    nome, dicionario = criar_dicionario(numero, dicionarios)  # Recebe o nome e os itens coletados.
    dicionarios[nome] = dicionario  # Registra o novo dicionário pelo nome.

# Repete a exibição, revisão e decisão de criar mais dicionários até confirmar o encerramento.
while True:  # Mantém a etapa ativa até o usuário confirmar que deseja finalizar.
    if dicionarios:  # Evita pedir revisão quando a quantidade inicial foi zero.
        exibir_dicionarios(dicionarios)  # Mostra os dicionários usando a função especializada.
        revisar_omissoes(dicionarios)  # Permite corrigir itens e altera o mapeamento original.
        exibir_dicionarios(dicionarios)  # Mostra novamente os dados, incluindo eventuais correções.
    else:  # Executa quando ainda não há nenhum dicionário criado.
        print("\nNenhum dicionário foi criado.")  # Informa que a lista está vazia antes da decisão.

    finalizar = False  # Registra se o usuário confirmou o encerramento.
    while True:  # Repete a pergunta de criação caso o usuário não tenha certeza.
        if perguntar_sim_nao("\nDeseja criar outro dicionário? (s/n): "):  # Chama a função de confirmação.
            break  # Sai da decisão para criar mais um dicionário.
        if perguntar_sim_nao("\nTem certeza de que deseja finalizar? (s/n): "):  # Confirma a resposta negativa.
            finalizar = True  # Marca que o usuário quer encerrar de fato.
            break  # Sai da decisão; o laço externo encerrará o programa.
        print("Tudo bem, vamos continuar com a criação dos dicionários.")  # Anuncia que a pergunta será repetida.

    if finalizar:  # Verifica o resultado da confirmação de encerramento.
        break  # Encerra o laço principal e finaliza esta etapa do programa.

    nome, dicionario = criar_dicionario(len(dicionarios) + 1, dicionarios)  # Cria mais um usando a mesma lógica.
    dicionarios[nome] = dicionario  # Guarda o novo dicionário para a próxima exibição e revisão.
