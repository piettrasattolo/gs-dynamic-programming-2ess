def busca_linear(lista_ligada, nome):
    nome = nome.strip().lower()
    for municipio in lista_ligada:
        if municipio.nome.lower() == nome:
            return municipio
    return None

def busca_parcial(lista_ligada, fragmento):
    fragmento = fragmento.strip().lower()
    resultados = []
    for municipio in lista_ligada:
        if fragmento in municipio.nome.lower():
            resultados.append(municipio)
    return resultados

def busca_binaria(lista_ordenada, nome):
    nome = nome.strip().lower()
    esquerda = 0
    direita = len(lista_ordenada) - 1

    while esquerda <= direita:
        meio = (esquerda + direita) // 2

        if lista_ordenada[meio].nome.lower() == nome:
            return lista_ordenada[meio]

        elif lista_ordenada[meio].nome.lower() < nome:
            esquerda = meio + 1

        else:
            direita = meio - 1

    return None
