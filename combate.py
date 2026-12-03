# Import das funções
from ia import escolherGolpeIA, escolherTransformacaoIA
from interface import exibirLifePointsAndTransformacao, exibicaoRodadas, exibirVitoria, exibirHabilidades, exibirOpcoes, exibirTransformacao
from regras import verificarEvolucaoDisponivel, obterHabilidadesDisponiveis

# Import de bibliotecas
import os
import time
import random

# Função para calcular o dano dos personagens
def calcularDano(atacante, defensor, habilidade):

    dano = atacante["ataque"] + habilidade["dano"]
    danoBruto = dano - defensor["defesa"]
    somaTotal = max(1, danoBruto)

    return somaTotal

########################

# Função para verificar se a habilidade tem cargas suficientes
def verificarCargas(habilidade):
    return habilidade.get("cargas", 1) > 0

########################

# Função para recarregar as habilidades
def atualizarRecarga(personagem, habilidadeUtilizada):
    for habilidade in personagem["golpes"]:
        if "cargas" not in habilidade:
            continue

        if habilidade is habilidadeUtilizada:
            habilidade["turnosSemUso"] = 0
        else:
            if habilidade["cargas"] < habilidade["cargasMaximas"]:
                habilidade["turnosSemUso"] += 1

                if habilidade["turnosSemUso"] >= habilidade["tempoRecarga"]:
                    habilidade["cargas"] += 1
                    habilidade["turnosSemUso"] = 0

########################

# Função para executar o turno do jogador
def executarTurnoJogador(jogador, adversario):
    # Exibe a rodada do player
    exibicaoRodadas(titulo="SEU TURNO")

    # Mostra as opções para o jogador
    exibirOpcoes()

    while True:
        # Estrutura Try com Except ValuuError para tratamento de alfabetos na escolha da opção.
        try:
            # Escolhe a ação
            escolherOpcao = int(input("Escolha uma opção: "))
        except ValueError:
            print("Digite apenas números!")
            continue

        print("\n") # pula linha

        # Se a escolha for igual a 1, mostra as habilidades do personagem
        if escolherOpcao == 1:
            # Estrutura de condição para verificar se o golpe escolhido é válido
            golpesDisponiveis = obterHabilidadesDisponiveis(jogador)

            exibirHabilidades(jogador)

            # Estrutura try para tratar entradas inválidas do jogador
            try:
                escolhaGolpe = int(input("Escolha o golpe que deseja utilizar: "))
            except ValueError:
                print("Digite apenas números!")
                exibirOpcoes()
                continue

            # Estrutura de condição pra printar na tela as habilidades em ordem númerica
            if 1 <= escolhaGolpe <= len(golpesDisponiveis):
                golpeEscolhido = golpesDisponiveis[escolhaGolpe - 1]

                if not verificarCargas(golpeEscolhido):
                    print("Essa habilidade está sem cargas!")
                    exibirOpcoes()
                    continue

                if "cargas" in golpeEscolhido:
                    golpeEscolhido["cargas"] -= 1

                atualizarRecarga(jogador, golpeEscolhido)

                # Calcula o dano do player
                danoEfetivo = calcularDano(jogador, adversario, golpeEscolhido)
                adversario["vidaAtual"] = max(0, adversario["vidaAtual"] - danoEfetivo)

                # Incrementa a energia da barra de transformação
                acumularEnergiaTransformacao(jogador, danoEfetivo) # jogador ganha energia por desferir dano
                acumularEnergiaTransformacao(adversario, danoEfetivo // 2) # adversário ganha energia por receber dano

                print(f"{jogador["nome"]} utilizou: {golpeEscolhido["nome"]}\n")

            elif escolhaGolpe == 0:
                exibirOpcoes()
                continue

            else:
                print("Digite o número correspondente ao menu!") # Caso o jogador digite um número maior ou menor que apresentado no menu
                exibirOpcoes()
                continue

        # Se a escolha for igual a 2, mostra as transformações do personagem
        elif escolherOpcao == 2:
            exibirTransformacao(jogador)

            # Estrutura try para tratar entradas inválidas do jogador
            try:
                escolherTransformacao = int(input("Escolha a transformação que deseja utilizar: "))
            except ValueError:
                print("Digite apenas números!")
                exibirOpcoes()
                continue

            # Estrutura de condição para verificar se a transformação é valida.
            if 1 <= escolherTransformacao <= len(jogador["transformacoes"]):
                transformacaoEscolhida = jogador["transformacoes"][escolherTransformacao - 1]

                resultado = transformacao(jogador, transformacaoEscolhida)

                if resultado == "ja_ativa":
                    print("Esta transformação já está ativa!")
                    exibirOpcoes()
                    continue

                elif resultado == "energia_insuficiente":
                    print("Você não tem energia suficiente para transformação!")
                    exibirOpcoes()
                    continue

                elif resultado == "regressao":
                    print("Você não pode regredir a transformação!")
                    exibirOpcoes()
                    continue

                elif resultado == "nivel_invalido":
                    print("Você não pode pular a transformação!")
                    exibirOpcoes()
                    continue

                elif resultado == "forma_atual_inexistente":
                    print("Erro interno: Não foi possível encontrar a forma atual do personagem!")
                    exibirOpcoes()
                    continue

                elif resultado == "sucesso":
                    return True

            elif escolherTransformacao == 0:
                exibirOpcoes()
                continue

            else:
                print("Digite o número correspondente ao menu!")
                exibirOpcoes()
                continue
            
            time.sleep(1)

        else:
            print("Digite o número correspondente ao menu!")
            exibirOpcoes()
            continue

        return True

########################

# Função para executar o turnodaIA
def executarTurnoIA(adversario, jogador):
     # Exibe a rodada do adversário
    exibicaoRodadas(titulo="TURNO DO ADVERSÁRIO")
    
    time.sleep(1)

    # escolha de habilidades da IA
    if adversario["vidaAtual"] > 0:
        transformacaoEscolhida = escolherTransformacaoIA(adversario)

        if transformacaoEscolhida is not None:
            resultado = transformacao(adversario, transformacaoEscolhida)

            if resultado == "sucesso":
                return

        # Permite a IA escolher um golpe
        golpeEscolhidoIA = escolherGolpeIA(adversario, jogador, calcularDano, verificarCargas)

        # Decrementa uma carga da habilidade usada da IA
        if "cargas" in golpeEscolhidoIA:
            golpeEscolhidoIA["cargas"] -= 1

        atualizarRecarga(adversario, golpeEscolhidoIA)

        danoEfetivoIA = calcularDano(adversario, jogador, golpeEscolhidoIA)
        jogador["vidaAtual"] = max(0, jogador["vidaAtual"] - danoEfetivoIA)

        acumularEnergiaTransformacao(adversario, danoEfetivoIA) # adversário ganha energia por desferir dano
        acumularEnergiaTransformacao(jogador, danoEfetivoIA // 2) # jogador ganha energia por receber dano

        print(f"{adversario["nome"]} utilizou {golpeEscolhidoIA["nome"]}!\n")
                    
        time.sleep(1)

########################

# Função para determinar quem será o primeiro a executar o turno
def determinarPrimeiro(jogador, adversario):
    if jogador["velocidade"] > adversario["velocidade"]:
        return "jogador"
    elif adversario["velocidade"] > jogador["velocidade"]:
        return "adversario"
    else:
        if jogador["ataque"] > adversario["ataque"]:
            return "jogador"
        elif adversario["ataque"] > jogador["ataque"]:
            return "adversario"
        else:
            return random.choice(["jogador", "adversario"])

########################

# Função para transformações
def transformacao(personagem, transformacao):
    if transformacao["ativo"]:
        return "ja_ativa"

    # Encontra a forma atual
    formaAtual = None

    for forma in personagem["transformacoes"]:
        if forma["ativo"]:
            formaAtual = forma
            break

    if formaAtual is None:
        return "forma_atual_inexistente"

    if transformacao["nivel"] <= forma["nivel"]:
        return "regressao"

    if transformacao["nivel"] != forma["nivel"] + 1:
        return "nivel_invalido"

    if personagem["energiaTransformacoesAtual"] < personagem["energiaTransformacoesMaxima"]:
        return "energia_insuficiente"

    formaAtual["ativo"] = False
    transformacao["ativo"] = True

    personagem["ataque"] += transformacao["ataqueBonus"]
    personagem["defesa"] += transformacao["defesaBonus"]
    personagem["velocidade"] += transformacao["velocidadeBonus"]

    atualizarHabilidadesTransformacao(personagem, transformacao)

    personagem["energiaTransformacoesAtual"] = 0

    return "sucesso"

########################

# Função para verificar se o personagem pode transformar
def verificarTransformacao(personagem):
    return personagem["energiaTransformacoesAtual"] >= personagem["energiaTransformacoesMaxima"]

########################

# Função para atualizar a habilidade conforma a transformação
def atualizarHabilidadesTransformacao(personagem, formaEscolhida):
    modificacoes = formaEscolhida.get("modificacoesHabilidades", {})

    for idHabilidade, atributos in modificacoes.items():
        for golpe in personagem["golpes"]:
            if golpe.get("id") == idHabilidade:
                golpe.update(atributos)
                break

########################

# Função para acumular energia da barra de transformação
def acumularEnergiaTransformacao(personagem, quantidade):
    # Se não existir outra evolução, encerra a função
    if not verificarEvolucaoDisponivel(personagem):
        return 

    # Acumula energia sem ultrapassar o limite
    personagem["energiaTransformacoesAtual"] = min(
        personagem["energiaTransformacoesMaxima"], 
        personagem["energiaTransformacoesAtual"] + quantidade
    )

########################

# Função para iniciar a luta
def lutar(jogador, adversario):
    # Limpar o terminal depois da escolha de personagens
    os.system("cls")
    os.system("clear")

    # Contador de rodadas
    rodadas = 1

    print("Lutem!\n")
    while jogador["vidaAtual"] > 0 and adversario["vidaAtual"] > 0:
        # Função que exibe as rodadas
        exibicaoRodadas(rodada = rodadas)
        time.sleep(1)

        # Exibe as informações relacionadas a vida de cada um
        exibirLifePointsAndTransformacao(jogador, adversario)
        time.sleep(1.5)

        # variável que recebe a função pra determinar quem vai começar primeiro
        primeiro = determinarPrimeiro(jogador, adversario)

        try:
            # Se o player for mais rápido que o adversário, ele começa primeiro
            if primeiro == "jogador":
                # Verifica se o golpe escolhido pelo usuário existe e tem cargas
                resultadoJogador = executarTurnoJogador(jogador, adversario)

                # Se o golpe não existir ou não tiver cargas, retorna falso
                if resultadoJogador is False:
                    continue

                # Condição pra verificar se o usuário já venceu
                if adversario["vidaAtual"] <= 0:
                    time.sleep(1)
                    # Exibe as informações relacionadas a vida de cada um
                    exibirLifePointsAndTransformacao(jogador, adversario)

                    # Mostra na tela que o player venceu
                    exibirVitoria(jogador)
                    break

                # Permite o adversário executar o turno dele
                executarTurnoIA(adversario, jogador)

                if jogador["vidaAtual"] <= 0:
                    time.sleep(1)
                    # Exibe as informações relacionadas a vida de cada um
                    exibirLifePointsAndTransformacao(adversario, jogador)

                    # Mostra na tela que o adversário venceu
                    exibirVitoria(adversario)
                    break

            #### Transição de turno ###

            # Se o adversário for mais rápido que o player, ele começa primeiro.
            else:
                # Verifica se o golpe escolhido pela IA existe e tem cargas
                resultadoIA = executarTurnoIA(adversario, jogador)

                # Condição pra verificar se o adversário já venceu
                if jogador["vidaAtual"] <= 0:
                    time.sleep(1)
                    # Exibe informações da vida dos personagens
                    exibirLifePointsAndTransformacao(jogador, adversario)

                    # Exibe que o adversário venceu a batalha
                    exibirVitoria(adversario)
                    break

                # Permite que o player execute o turno dele
                executarTurnoJogador(jogador, adversario)
                
                # Condição pra verificar se o usuário já venceu
                if adversario["vidaAtual"] <= 0:
                    time.sleep(1)
                    # Exibe as informações relacionadas a vida de cada um
                    exibirLifePointsAndTransformacao(jogador, adversario)
                
                    # Mostra na tela que o player venceu
                    exibirVitoria(jogador)
                    break

            # Incrementa o valor na variável rodadas
            rodadas += 1

        except ValueError:
            print("Digite apenas números!")