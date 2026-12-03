# Import das bibliotecas
import random

# Import das funções
from regras import obterHabilidadesDisponiveis

# Função para escolha de golpes do adversário
def escolherGolpeIA(adversario, jogador, calcularDano, verificarCargas):
    golpesDisponiveis = []

    # Percorre o dicionário de golpes, e caso existe e tenha cargas, envia o valor para a lista golpesDisponiveis
    for golpe in obterHabilidadesDisponiveis(adversario):
        if verificarCargas(golpe):
            golpesDisponiveis.append(golpe)

    # Percorre a lista de golpesDisponiveis para ver se um pode finalizar o player
    for golpe in golpesDisponiveis:
        danoEfetivo = calcularDano(adversario, jogador, golpe)

        if danoEfetivo >= jogador["vidaAtual"]:
            return golpe

    # Caso não tenha, escolhe uma habilidade que possui cargas e pode ser utilizada
    if golpesDisponiveis:
        return random.choice(golpesDisponiveis)

    return None

# Função para escolher transformação da IA
def escolherTransformacaoIA(adversario):
    # Verifica se a barra de energia está no máximo para transformar.
    if adversario["energiaTransformacoesAtual"] >= adversario["energiaTransformacoesMaxima"]:
        for forma in adversario["transformacoes"]:
            if forma["ativo"]:
                nivelAtual = forma["nivel"]
                break

        # Procura próxima transformação
        for forma in adversario["transformacoes"]:
            if forma["nivel"] == nivelAtual + 1:
                return forma

    return None