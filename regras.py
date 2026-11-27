# Função para verificar se a evolução está disponível
def verificarEvolucaoDisponivel(personagem):
    nivelAtual = None

    for forma in personagem["transformacoes"]:
        if forma["ativo"]:
            nivelAtual = forma["nivel"]
            break

    if nivelAtual is None:
        return False

    return any(
        forma["nivel"] > nivelAtual
        for forma in personagem["transformacoes"]
    )