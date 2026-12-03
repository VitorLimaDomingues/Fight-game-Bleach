from interface import informacaoDosPersonagens

import os

# Função para criação dos personagens
def criarPersonagem(nome, vidaAtual, vidaMaxima , ataque, defesa, velocidade, golpes, transformacao, energiaTransformacaoAtual, energiaTransformacaoMaxima):
    personagem = {
        "nome": nome,
        "vidaAtual": vidaAtual,
        "vidaMaxima": vidaMaxima,
        "energiaTransformacoesAtual": energiaTransformacaoAtual,
        "energiaTransformacoesMaxima": energiaTransformacaoMaxima,
        "ataque": ataque,
        "defesa": defesa,
        "velocidade": velocidade,
        "golpes": golpes,
        "transformacoes": transformacao
    }

    return personagem

########################

# Golpes e Transformações

# Ichigo Kurosaki
ichigoHabilidades = [
    {"nome": "Estocada", "dano": 12},
    {"id": "getsuga", "nome": "Getsuga Tenshou", "dano": 25, "cargas": 3, "cargasMaximas": 3, "turnosSemUso": 0, "tempoRecarga": 2}
]

ichigoTransformacoes = [
    {"tipo": "Shikai - Zangetsu", "ativo": True, "nivel": 0},
    {"tipo": "Bankai - Tensa Zangetsu", "ativo": False, "ataqueBonus": 10, "defesaBonus": 7, "velocidadeBonus": 12, "nivel": 1, 
        "modificacoesHabilidades": {"getsuga": {"nome": "Getsuga Tenshou Negro", "dano": 30, "cargas": 2, "cargasMaximas": 5}}}
]

# Ulquiorra Ciffer
ulquiorraHabilidades = [
    {"nome": "Estocada", "dano": 10},
    {"id": "cero", "nome": "Cero", "dano": 20, "cargas": 3, "cargasMaximas": 3, "turnosSemUso": 0, "tempoRecarga": 2},
    {"id": "cero_oscuras", "nome": "Cero Oscuras", "dano": 30, "cargas": 1, "cargasMaximas": 2, "turnosSemUso": 0, "tempoRecarga": 3, "nivelNecessario": 1}
]

ulquiorraTransformacoes = [
    {"tipo": "Base", "ativo": True, "nivel": 0},
    {"tipo": "Resurrección - Murciélago", "ativo": False, "ataqueBonus": 5, "defesaBonus": 5, "velocidadeBonus": 5, "nivel": 1}
]

########################

# Criando os personagens através da função criarPersonagem
ichigo = criarPersonagem(nome="Ichigo Kurosaki", 
                        vidaAtual=100, vidaMaxima=100, 
                        energiaTransformacaoAtual=0, energiaTransformacaoMaxima=100,
                        ataque=5, defesa=8, velocidade=12, 
                        golpes=ichigoHabilidades, transformacao=ichigoTransformacoes
                        )

ulquiorra = criarPersonagem(nome="Ulquiorra Ciffer", 
                        vidaAtual=100, vidaMaxima=100, 
                        energiaTransformacaoAtual=0, energiaTransformacaoMaxima=100, 
                        ataque=7, defesa=10, velocidade=15, 
                        golpes=ulquiorraHabilidades, transformacao=ulquiorraTransformacoes
                        )

# Função para escolha de personagem
def escolherPersonagem(personagens):
    while True:
        try:
            for indice, personagem in enumerate(personagens, start=1):
                print(f"{indice} - {personagem["nome"]}")

            escolha = int(input("Escolha um personagem: "))
            print("\n")

            if 1 <= escolha <= len(personagens):
                personagemEscolhido = personagens[escolha - 1]

                informacaoDosPersonagens(personagemEscolhido)

                confirmar = str(input("\nDeseja escolher ele mesmo (S/N): ")).strip().upper()
                print("\n")

                if confirmar == "S":
                    os.system("cls")
                    return personagemEscolhido
                else:
                    os.system("cls")
               
            else:
                print("Personagem inexistente! Tente novamente.")


        except ValueError:
            print("Digite apenas números!")

# Função para que o usuário escolha seu adversário
def escolherAdversario(personagens):
    while True:
        try:
            for indice, personagem in enumerate(personagens, start=1):
                print(f"{indice} - {personagem["nome"]}")

            escolha = int(input("Escolha seu adversário: "))
            print("\n")

            if 1 <= escolha <= len(personagens):
                personagemAdversario = personagens[escolha - 1]

                informacaoDosPersonagens(personagemAdversario)

                confirmar = str(input("Deseja escolher ele mesmo (S/N): ")).strip().upper()

                if confirmar == "S":
                    os.system("cls")
                    return personagemAdversario
                else:
                    os.system("cls")

            else:
                print("Personagem inexistente! Tente novamente.")

        except ValueError:
            print("Digite apenas números!")