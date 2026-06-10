import csv
import os

from modelos.municipio import Municipio
from estruturas.lista_ligada import LinkedList

def carregar_csv(caminho):
    lista = LinkedList()

    if not os.path.exists(caminho):
        raise FileNotFoundError(f"Arquivo nao encontrado: {caminho}")

    try:
        with open(caminho, mode="r", encoding="utf-8") as arquivo:
            leitor = csv.DictReader(arquivo)
            for linha in leitor:
                try:
                    municipio = Municipio(
                        codigo=linha["codigo"],
                        nome=linha["nome"],
                        estado=linha["estado"],
                        regiao=linha["regiao"],
                        populacao=linha["populacao"],
                        cobertura_4g=linha["cobertura_4g"],
                        cobertura_fibra=linha["cobertura_fibra"],
                        velocidade_media=linha["velocidade_media"],
                        operadoras=linha["operadoras"]
                    )
                    lista.insert_at_end(municipio)
                except Exception as e:
                    print(f"  Erro ao ler linha: {e}")

    except Exception as e:
        raise Exception(f"Erro ao abrir o arquivo: {e}")

    return lista
