def intercalar(esquerda, direita, chave, reverso):
    resultado = []
    i = 0
    j = 0

    while i < len(esquerda) and j < len(direita):
        val_esq = obter_valor(esquerda[i], chave)
        val_dir = obter_valor(direita[j], chave)

        if reverso:
            if val_esq >= val_dir:
                resultado.append(esquerda[i])
                i += 1
            else:
                resultado.append(direita[j])
                j += 1
        else:
            if val_esq <= val_dir:
                resultado.append(esquerda[i])
                i += 1
            else:
                resultado.append(direita[j])
                j += 1

    while i < len(esquerda):
        resultado.append(esquerda[i])
        i += 1

    while j < len(direita):
        resultado.append(direita[j])
        j += 1

    return resultado

def obter_valor(municipio, chave):
    if chave == "indice":
        return municipio.indice_conectividade()
    if chave == "nome":
        return municipio.nome.lower()
    return getattr(municipio, chave, 0)

def merge_sort(lista, chave="nome", reverso=False):
    if len(lista) <= 1:
        return lista
    meio = len(lista) // 2
    esquerda = lista[:meio]
    direita = lista[meio:]

    esquerda = merge_sort(esquerda, chave, reverso)
    direita = merge_sort(direita, chave, reverso)

    return intercalar(esquerda, direita, chave, reverso)
