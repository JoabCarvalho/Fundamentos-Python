# Define uma função que aceita qualquer quantidade de argumentos posicionais.
def somarNumeros(*args):  # O * reúne os valores recebidos em uma tupla chamada args.
    total = 0  # Inicializa o acumulador antes de somar os valores.

    for i in args:  # Percorre cada valor que foi reunido em args.
        total += i  # Acrescenta o valor atual ao acumulador.
    return total  # Devolve a soma para o ponto em que a função foi chamada.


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

# Exibe argumentos nomeados, que chegam reunidos em um dicionário chamado kwargs.
def argumentosVariados(**kwargs):  # O ** reúne os argumentos nomeados passados na chamada.
    for chave, valor in kwargs.items():  # items() fornece cada par, separado em chave e valor.
        print(f"{chave}: {valor}")  # Mostra o nome do argumento e o valor correspondente.


# Solicita uma quantidade inteira e garante que não seja menor que o mínimo.
def solicitar_quantidade(pergunta, minimo=0):  # Recebe o texto da pergunta e o menor valor permitido.
    while True:  # Mantém a solicitação ativa até receber uma resposta válida.
        try:  # Tenta converter a resposta do usuário para inteiro.
            quantidade = int(input(pergunta))  # Exibe a pergunta recebida e lê a resposta.
            if quantidade < minimo:  # Confere se a quantidade respeita o limite inferior.
                print(f"Digite uma quantidade igual ou maior que {minimo}.")  # Informa o limite necessário.
                continue  # Retorna ao início do laço para perguntar novamente.
            return quantidade  # Entrega a quantidade válida para a função chamadora.
        except ValueError:  # Ocorre quando o usuário digita algo que não é inteiro.
            print("Digite uma quantidade inteira válida.")  # Explica como corrigir a resposta.


# Converte respostas afirmativas ou negativas em True ou False.
def perguntar_sim_nao(pergunta):  # Recebe o texto que será exibido em cada tentativa.
    while True:  # Repete a pergunta até reconhecer uma resposta afirmativa ou negativa.
        resposta = input(pergunta).strip().lower()  # Remove espaços e normaliza letras maiúsculas.
        if resposta in ("s", "sim", "yes", "y"):  # Reconhece formas afirmativas em português e inglês.
            return True  # Devolve True à função que fez a pergunta.
        if resposta in ("n", "não", "nao", "no"):  # Reconhece formas negativas em português e inglês.
            return False  # Devolve False à função que fez a pergunta.
        print("Responda com sim ou não.")  # Orienta o usuário quando a resposta não é reconhecida.


# Cria um dicionário, recolhe seus itens e devolve seu nome junto com seu conteúdo.
def criar_dicionario(numero_dicionario, dicionarios):  # Recebe a posição e os nomes já usados.
    while True:  # Repete até receber um nome não vazio e ainda não utilizado.
        nome = input(  # Solicita um nome que identificará o dicionário durante o programa.
            f"Digite um nome para o {numero_dicionario}º dicionário: "
        ).strip()
        if not nome:  # Verifica se o nome ficou vazio após remover espaços.
            print("O nome do dicionário não pode ficar vazio.")  # Pede que o usuário informe um nome.
        elif nome in dicionarios:  # Evita sobrescrever um dicionário com o mesmo nome.
            print("Já existe um dicionário com esse nome.")  # Solicita um nome diferente.
        else:  # Executa quando o nome é válido e ainda não está em uso.
            break  # Sai do laço de validação do nome.

    quantidade_itens = solicitar_quantidade(  # Reutiliza a função de validação da quantidade.
        f"Quantos itens deseja inserir no dicionário '{nome}'? "
    )
    dicionario = {}  # Cria o dicionário vazio que receberá os pares informados.

    for i in range(quantidade_itens):  # Repete a leitura para cada item solicitado.
        chave = input(f"Digite a chave do item {i + 1}: ")  # Lê o nome usado para localizar o valor.
        valor = input(f"Digite o valor do item {i + 1}: ")  # Lê o conteúdo associado à chave.
        dicionario[chave] = valor  # Armazena ou atualiza o par dentro do dicionário.

    while not perguntar_sim_nao(  # Chama a função de confirmação para verificar se faltam itens.
        f"Todos os itens do dicionário '{nome}' foram informados? (s/n): "
    ):
        chave = input("Digite a chave do item que faltou: ")  # Solicita a chave do item adicional.
        valor = input("Digite o valor do item que faltou: ")  # Solicita o valor correspondente.
        dicionario[chave] = valor  # Acrescenta o novo par antes de voltar à confirmação.

    return nome, dicionario  # Devolve ambos para quem chamou criar_dicionario.


# Exibe cada dicionário pelo nome e reutiliza argumentosVariados para mostrar seus itens.
def exibir_dicionarios(dicionarios):  # Recebe o mapeamento que associa nomes a dicionários.
    print("\nDicionários informados:")  # Marca o início da listagem.
    for nome, dicionario in dicionarios.items():  # Percorre cada nome e seu dicionário associado.
        print(f"\nDicionário '{nome}':")  # Identifica qual dicionário está sendo mostrado.
        if dicionario:  # Confere se existe pelo menos um par para exibir.
            argumentosVariados(**dicionario)  # Desempacota os pares como argumentos nomeados.
        else:  # Executa quando o dicionário não contém itens.
            print("(vazio)")  # Informa explicitamente que não há pares armazenados.


# Permite completar qualquer dicionário, chamando a função de resposta sim/não.
def revisar_omissoes(dicionarios):  # Recebe o mesmo mapeamento para atualizar seu conteúdo.
    while perguntar_sim_nao("\nFicou algum item de fora? (s/n): "):  # Continua enquanto houver omissões.
        while True:  # Repete até receber o nome de um dicionário existente.
            nome_dicionario = input(  # Solicita o nome usado como chave do mapeamento externo.
                "Em qual dicionário deseja inserir o item? "
                f"({', '.join(dicionarios.keys())}): "  # Mostra os nomes disponíveis para seleção.
            ).strip()  # Remove espaços extras antes de comparar o nome.
            if nome_dicionario in dicionarios:  # Confere se o nome existe no mapeamento.
                break  # Sai da validação e permite informar o par.
            print("Digite o nome de um dos dicionários exibidos.")  # Explica como corrigir o nome.

        chave = input("Digite a chave que deseja informar: ")  # Lê a nova chave.
        valor = input("Digite o valor que deseja informar: ")  # Lê o valor associado à nova chave.
        dicionarios[nome_dicionario][chave] = valor  # Atualiza diretamente o dicionário selecionado.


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
