# Define uma função sem parâmetros que apresenta uma saudação fixa.
def saudacaoDoCurso():
    """Exibe uma mensagem de boas-vindas no terminal."""
    print("\nBem-vindo ao curso de Python!\n")

# Executa a função para mostrar a saudação fixa.
saudacaoDoCurso()

# Define uma função que recebe dois números e retorna o resultado da soma.
def somaNumeros(a, b):
    """Calcula e retorna a soma dos valores recebidos."""
    return a + b

# Solicita o primeiro número; input() retorna texto, por isso convertemos a vírgula decimal em ponto.
entrada_a = input("Digite o primeiro número: ")
# Converte o texto digitado para um número com ponto decimal e permite casas decimais.
a = float(entrada_a.replace(",", "."))

# Solicita o segundo número e realiza a mesma conversão.
entrada_b = input("Digite o segundo número: ")
b = float(entrada_b.replace(",", "."))

# Chama a função somaNumeros() com os dois números convertidos.
soma = somaNumeros(a, b)
# Exibe os valores digitados e o resultado da soma.
print(f"A soma de {entrada_a} e {entrada_b} é {soma}.")

print("\n")
# Define uma função com um parâmetro opcional chamado mensagem.
def saudacaoPersonalizada(nome, mensagem = 'Olá'):
    """Exibe uma saudação usando o nome e uma mensagem personalizada."""
    print(f'{mensagem}, {nome}!')

# Como mensagem não foi informada, a função usa o valor padrão "Olá".
saudacaoPersonalizada('João')

print("\n")
# Informa a mensagem "Bem-vinda" explicitamente como segundo argumento.
saudacaoPersonalizada('Maria', 'Bem-vinda')

print("\n")
# Solicita ao usuário o nome que será usado nas próximas saudações.
pessoa = input("\nDigite o nome de uma pessoa: ")

# Usa o valor padrão "Olá", pois não foi passada uma mensagem.
saudacaoPersonalizada(pessoa)

# Usa uma mensagem personalizada passada explicitamente.
saudacaoPersonalizada(pessoa, 'Seja bem-vindo(a)')

# Usa uma mensagem mais extensa passada explicitamente.
saudacaoPersonalizada(pessoa, 'Olá, seja bem-vindo(a) ao curso de Python!')

# Os argumentos são posicionais: o texto longo é usado como nome e pessoa é usada como mensagem.
saudacaoPersonalizada(pessoa, 'Olá, seja bem-vindo(a) ao curso de Python! Aproveite o aprendizado!')
