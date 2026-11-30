from regras import verificarEvolucaoDisponivel, obterHabilidadesDisponiveis

# Função exibir informação dos personagens
def informacaoDosPersonagens(personagem):
    print("=" * 35)
    print(" " * 10 + f"{personagem["nome"]}")
    print("=" * 35)
    print(f"Vida: {personagem["vidaMaxima"]} | Ataque: {personagem["ataque"]} | Defesa: {personagem["defesa"]} | Velocidade: {personagem["velocidade"]}\n")

    print("HABILIDADES")
    print("-" * 30)
    for golpe in personagem["golpes"]:
        print(f"- {golpe['nome']} | Dano: {golpe['dano']}")
    print("-" * 30)

########################

# Função para exibir HP (health points) dos personagens
def informacaoDaVidaDosPersonagens(personagem):
    VERDE = "\033[32m"
    AMARELO = "\033[33m"
    VERMELHO = "\033[31m"
    RESET = "\033[0m"

    tamanhoDaBarra = 20 # Define tamanho da barra
    proporcao = personagem["vidaAtual"] / personagem["vidaMaxima"] # faz o cálculo da divisão da vida atual pela vida máxima
    
    blocosPreenchidos = int(proporcao * tamanhoDaBarra) # faz o cálculo de multiplicação pra descobrir quantos caracteres serão preenchidos
    blocosVazios = tamanhoDaBarra - blocosPreenchidos

    barraPrenchida = "█" * blocosPreenchidos
    barraVazia = "░" * blocosVazios

    barra = barraPrenchida + barraVazia 

    if proporcao > 0.5:
        cor = VERDE
    elif proporcao > 0.2:
        cor = AMARELO
    else:
        cor = VERMELHO

    print(cor + barra + RESET + f" HP: {personagem["vidaAtual"]}")

#######################

# Função para exibir a barra de transformação dos personagens
def informacaoDaTransformacaoDosPersonagens(personagem):
    ROXO = "\033[95m"
    RESET = "\033[0m"

    tamanhoDaBarra = 20
    proporcao = min(1, personagem["energiaTransformacoesAtual"] / personagem["energiaTransformacoesMaxima"])

    blocosPreenchidos = int(proporcao * tamanhoDaBarra)
    blocosVazios = tamanhoDaBarra - blocosPreenchidos

    barraPrenchida = "█" * blocosPreenchidos
    barraVazia = "░" * blocosVazios

    barra = barraPrenchida + barraVazia

    # Estrutura de condição para mostrar na tela a barra de transformação dos personagens
    if not verificarEvolucaoDisponivel(personagem):
        print(f"{ROXO}{'█' * tamanhoDaBarra}{RESET}" + f" Despertar: MAX")
    elif proporcao >= 1:
        print(f"{ROXO}{barra}{RESET}" + f" Despertar: {personagem["energiaTransformacoesAtual"]}")
    else:
        print(f"{barra} Despertar: {personagem["energiaTransformacoesAtual"]}")

########################

# Função para exibir o HP e a Transformacao dos personagens
def exibirLifePointsAndTransformacao(jogador, adversario):
    print(f"{jogador["nome"]} | {exibirFormaAtual(jogador)}")
    informacaoDaVidaDosPersonagens(jogador)
    print("\n")
    informacaoDaTransformacaoDosPersonagens(jogador)
    print("\n")
    print(f"{adversario["nome"]} | {exibirFormaAtual(adversario)}")
    informacaoDaVidaDosPersonagens(adversario)
    print("\n")
    informacaoDaTransformacaoDosPersonagens(adversario)
    print("\n")

########################

# Função para exibir a forma atual que o personagem está
def exibirFormaAtual(personagem):
    for forma in personagem["transformacoes"]:
        if forma["ativo"] is True:
            return f"Forma: {forma["tipo"]}"

########################

# Função para exibir as situações das rodadas
def exibicaoRodadas(titulo="RODADA", rodada = None):
    largura = 30 # controla a formatação das rodadas

    if rodada is not None:
        titulo = f"{titulo} {rodada}"

    print(f"""
{"=" * largura}
{titulo:^{largura}}
{"=" * largura}
""")

########################

# Função para exibir o vencedor da batalha
def exibirVitoria(vencedor):
    largura = 30 # controla a formatação
    mensagem = f"{vencedor["nome"]} VENCEU!"

    print("=" * largura)
    print(f"{mensagem:^{largura}}")
    print("=" * largura)

########################

# Função para exibir as habilidades do personagem
def exibirHabilidades(jogador):
    largura = 30 # controla a formatação

    golpesDisponiveis = obterHabilidadesDisponiveis(jogador)

    print("HABILIDADES")
    print("-" * largura)
    for indice, golpe in enumerate(golpesDisponiveis, start=1):
        if "cargas" in golpe:
            print(f"{indice} - {golpe["nome"]} | Dano: {golpe["dano"]} | Cargas: {golpe["cargas"]}")
        else:
            print(f"{indice} - {golpe["nome"]} | Dano: {golpe["dano"]}")
    
    print("-" * largura)

    print("Pressione 0 para voltar para o menu de opções")

########################

# Função para exibir as transformações
def exibirTransformacao(personagem):
    largura = 30

    print("TRANSFORMAÇÕES")
    print("-" * largura)
    for indice, transformacao in enumerate(personagem["transformacoes"], start=1):
        if transformacao["ativo"]:
            print(f"{indice} - {transformacao["tipo"]} (ATIVO)")
        else:
            print(f"{indice} - {transformacao["tipo"]}")

    print("-" * largura)

    print("Pressione 0 para voltar para o menu de opções")

########################

# Função para exibir as opções do jogador
def exibirOpcoes():
    largura = 30

    print("-" * largura)
    print("1. Habilidades")
    print("2. Transformações")
    print("-" * largura)

########################