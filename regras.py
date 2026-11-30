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

# Verifica se a habilidade está disponivel com base na transformação do personagem
def verificarHabilidadeDisponivel(personagem, habilidade):
    for forma in personagem["transformacoes"]:
        if forma["ativo"]:
            return forma["nivel"] >= habilidade.get("nivelNecessario", 0)

    return False

# Função para obter a habilidade
def obterHabilidadesDisponiveis(personagem):
    return [
        golpe for golpe in personagem["golpes"]
        if verificarHabilidadeDisponivel(personagem, golpe)
    ]