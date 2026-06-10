def calcular_estatisticas(lista_ligada):
    if lista_ligada.is_empty():
        return None

    municipios = list(lista_ligada)
    total = len(municipios)

    soma_vel = 0
    soma_4g = 0
    soma_fibra = 0
    soma_indice = 0
    soma_pop = 0
    exclusao_digital = 0

    for m in municipios:
        soma_vel += m.velocidade_media
        soma_4g += m.cobertura_4g
        soma_fibra += m.cobertura_fibra
        soma_indice += m.indice_conectividade()
        soma_pop += m.populacao
        if m.cobertura_4g < 50:
            exclusao_digital += 1

    stats = {
        "total": total,
        "populacao_total": soma_pop,
        "vel_media": soma_vel / total,
        "vel_min": min(m.velocidade_media for m in municipios),
        "vel_max": max(m.velocidade_media for m in municipios),
        "cobertura_4g_media": soma_4g / total,
        "cobertura_fibra_media": soma_fibra / total,
        "indice_medio": soma_indice / total,
        "exclusao_digital": exclusao_digital
    }

    return stats

def exibir_estatisticas(stats):
    if stats is None:
        print("Nenhum dado disponivel.")
        return

    print("-" * 50)
    print(f"  Total de municipios : {stats['total']}")
    print(f"  Populacao total     : {stats['populacao_total']:,} habitantes")
    print(f"  Exclusao digital    : {stats['exclusao_digital']} municipios (cobertura 4G < 50%)")
    print("-" * 50)
    print(f"  Velocidade media    : {stats['vel_media']:.1f} Mbps")
    print(f"  Velocidade minima   : {stats['vel_min']:.1f} Mbps")
    print(f"  Velocidade maxima   : {stats['vel_max']:.1f} Mbps")
    print("-" * 50)
    print(f"  Cobertura 4G media  : {stats['cobertura_4g_media']:.1f}%")
    print(f"  Cobertura fibra med.: {stats['cobertura_fibra_media']:.1f}%")
    print(f"  Indice medio        : {stats['indice_medio']:.1f}")
    print("-" * 50)


def piores_municipios(lista_ligada, n=10):
    municipios = list(lista_ligada)
    ordenados = sorted(municipios, key=lambda m: m.indice_conectividade())
    return ordenados[:n]


def melhores_municipios(lista_ligada, n=10):
    municipios = list(lista_ligada)
    ordenados = sorted(municipios, key=lambda m: m.indice_conectividade(), reverse=True)
    return ordenados[:n]
