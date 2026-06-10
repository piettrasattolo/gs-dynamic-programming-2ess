import os
from datetime import datetime

from estruturas.lista_ligada import LinkedList
from estruturas.pilha import Pilha
from estruturas.fila import Fila
from algoritmos.busca import busca_linear, busca_binaria, busca_parcial
from algoritmos.ordenacao import merge_sort
from utils.csv_loader import carregar_csv
from utils.estatisticas import calcular_estatisticas, exibir_estatisticas, piores_municipios, melhores_municipios

CAMINHO_CSV = os.path.join(os.path.dirname(__file__), "data", "conectividade.csv")

lista = LinkedList()    
historico = Pilha()     
fila_analise = Fila()   

log = []

dados_carregados = False

def registrar(acao):
    hora = datetime.now().strftime("%H:%M:%S")
    entrada = f"[{hora}] {acao}"
    log.append(entrada)
    historico.push(entrada)


def pausar():
    input("\nPressione Enter para continuar...")


def limpar():
    os.system("cls" if os.name == "nt" else "clear")


def exibir_menu():
    print("   GEOCONNECT - Menu Principal")
    if dados_carregados:
        print(f"  Dados: {len(lista)} municipios carregados")
        print(f"  Fila:  {len(fila_analise)} municipio(s) aguardando")
    else:
        print("  Dados: nao carregados")
    print("------------------------------")
    print("  1 - Carregar dados")
    print("  2 - Listar municipios")
    print("  3 - Buscar municipio")
    print("  4 - Ordenar registros")
    print("  5 - Exibir estatisticas")
    print("  6 - Pior conectividade")
    print("  7 - Melhor conectividade")
    print("  8 - Historico de consultas")
    print("  9 - Processar fila de analises")
    print("  0 - Sair")
    print("------------------------------")

def carregar():
    global lista, dados_carregados

    print("\n--- Carregar Dados ---")
    print(f"Arquivo: {CAMINHO_CSV}")

    try:
        lista = carregar_csv(CAMINHO_CSV)
        dados_carregados = True
        print(f"\n{len(lista)} municipios carregados com sucesso!")
        registrar(f"Dados carregados: {len(lista)} municipios")
    except FileNotFoundError as e:
        print(f"Erro: {e}")
    except Exception as e:
        print(f"Erro inesperado: {e}")

    pausar()

def listar():
    if not dados_carregados:
        print("\nCarregue os dados primeiro (opcao 1).")
        pausar()
        return

    print(f"\n--- Lista de Municipios ({len(lista)} registros) ---\n")
    i = 1
    for municipio in lista:
        print(f"  {i}. {municipio}")
        i += 1

    registrar(f"Listagem de municipios")
    pausar()

def buscar():
    if not dados_carregados:
        print("\nCarregue os dados primeiro (opcao 1).")
        pausar()
        return

    print("\n--- Buscar Municipio ---")
    print("  1 - Busca Linear  (qualquer ordem)")
    print("  2 - Busca Binaria (precisa estar ordenado por nome)")
    print("  3 - Busca Parcial (encontra por fragmento)")

    tipo = input("Tipo de busca: ").strip()
    nome = input("Nome do municipio: ").strip()

    if not nome:
        print("Nome nao informado.")
        pausar()
        return

    if tipo == "1":
        resultado = busca_linear(lista, nome)
        if resultado:
            print(f"\nMunicipio encontrado (Busca Linear):\n  {resultado}")
            adicionar_fila(resultado)
        else:
            print(f"\nMunicipio '{nome}' nao encontrado.")
        registrar(f"Busca Linear: '{nome}'")

    elif tipo == "2":
        lista_py = merge_sort(lista.to_list(), chave="nome")
        resultado = busca_binaria(lista_py, nome)
        if resultado:
            print(f"\nMunicipio encontrado (Busca Binaria):\n  {resultado}")
            adicionar_fila(resultado)
        else:
            print(f"\nMunicipio '{nome}' nao encontrado.")
        registrar(f"Busca Binaria: '{nome}'")

    elif tipo == "3":
        resultados = busca_parcial(lista, nome)
        if resultados:
            print(f"\n{len(resultados)} resultado(s) encontrado(s):")
            for m in resultados:
                print(f"  - {m}")
            if resultados:
                adicionar_fila(resultados[0])
        else:
            print(f"\nNenhum municipio com '{nome}' no nome.")
        registrar(f"Busca Parcial: '{nome}'")

    else:
        print("Opcao invalida.")

    pausar()

def adicionar_fila(municipio):
    resp = input(f"\nAdicionar '{municipio.nome}' a fila de analise? (s/n): ").strip().lower()
    if resp == "s":
        fila_analise.enqueue(municipio)
        print(f"'{municipio.nome}' adicionado a fila.")

def ordenar():
    if not dados_carregados:
        print("\nCarregue os dados primeiro (opcao 1).")
        pausar()
        return

    print("\n--- Ordenar Municipios (Merge Sort) ---")
    print("  1 - Nome")
    print("  2 - Populacao")
    print("  3 - Cobertura 4G")
    print("  4 - Cobertura de fibra")
    print("  5 - Velocidade media")
    print("  6 - Indice de conectividade")

    opcao = input("Criterio: ").strip()

    chaves = {
        "1": "nome",
        "2": "populacao",
        "3": "cobertura_4g",
        "4": "cobertura_fibra",
        "5": "velocidade_media",
        "6": "indice"
    }

    if opcao not in chaves:
        print("Opcao invalida.")
        pausar()
        return

    chave = chaves[opcao]
    ordem = input("Ordem crescente? (s/n): ").strip().lower()
    reverso = (ordem == "n")

    lista_py = lista.to_list()
    lista_ordenada = merge_sort(lista_py, chave=chave, reverso=reverso)
    lista.from_list(lista_ordenada)

    dir_str = "decrescente" if reverso else "crescente"
    print(f"\nMunicicios ordenados por '{chave}' ({dir_str}).")
    registrar(f"Ordenacao: chave='{chave}', ordem={dir_str}")
    pausar()

def estatisticas():
    if not dados_carregados:
        print("\nCarregue os dados primeiro (opcao 1).")
        pausar()
        return

    print("\n--- Estatisticas Gerais ---")
    stats = calcular_estatisticas(lista)
    exibir_estatisticas(stats)
    registrar("Visualizacao de estatisticas")
    pausar()

def pior_conectividade():
    if not dados_carregados:
        print("\nCarregue os dados primeiro (opcao 1).")
        pausar()
        return

    try:
        n = int(input("Quantos municipios exibir? (padrao 10): ").strip() or "10")
    except ValueError:
        n = 10

    print(f"\n--- {n} Municipios com Pior Conectividade ---\n")
    piores = piores_municipios(lista, n)
    for i, m in enumerate(piores, start=1):
        print(f"  {i}. [Indice: {m.indice_conectividade():.1f}] {m.nome}/{m.estado} | "
              f"4G: {m.cobertura_4g:.1f}% | Vel: {m.velocidade_media:.1f} Mbps")

    registrar(f"Piores {n} municipios exibidos")
    pausar()

def melhor_conectividade():
    if not dados_carregados:
        print("\nCarregue os dados primeiro (opcao 1).")
        pausar()
        return

    try:
        n = int(input("Quantos municipios exibir? (padrao 10): ").strip() or "10")
    except ValueError:
        n = 10

    print(f"\n--- {n} Municipios com Melhor Conectividade ---\n")
    melhores = melhores_municipios(lista, n)
    for i, m in enumerate(melhores, start=1):
        print(f"  {i}. [Indice: {m.indice_conectividade():.1f}] {m.nome}/{m.estado} | "
              f"4G: {m.cobertura_4g:.1f}% | Vel: {m.velocidade_media:.1f} Mbps")

    registrar(f"Melhores {n} municipios exibidos")
    pausar()

def exibir_historico():
    print("\n--- Historico de Consultas (Pilha) ---")
    print("A pilha mostra a ultima consulta primeiro (LIFO)\n")
    historico.exibir()
    pausar()

def processar_fila():
    print("\n--- Processar Fila de Analises ---")

    if fila_analise.is_empty():
        print("A fila esta vazia. Use a busca para adicionar municipios.")
        pausar()
        return

    print(f"Ha {len(fila_analise)} municipio(s) na fila.")
    resp = input("Processar todos? (s/n): ").strip().lower()

    if resp != "s":
        pausar()
        return

    processados = 0
    while not fila_analise.is_empty():
        m = fila_analise.dequeue()
        processados += 1
        indice = m.indice_conectividade()

        if indice < 30:
            situacao = "CRITICO"
        elif indice < 55:
            situacao = "ALERTA"
        elif indice < 75:
            situacao = "REGULAR"
        else:
            situacao = "BOM"

        print(f"\n[{processados}] {m.nome}/{m.estado}")
        print(f"    Indice: {indice:.1f} - Situacao: {situacao}")
        print(f"    4G: {m.cobertura_4g:.1f}% | Fibra: {m.cobertura_fibra:.1f}% | "
              f"Vel: {m.velocidade_media:.1f} Mbps | Pop: {m.populacao:,}")

    print(f"\n{processados} municipio(s) processado(s).")
    registrar(f"Fila processada: {processados} municipio(s)")
    pausar()

def main():
    print("Iniciando GeoConnect...")

    while True:
        limpar()
        exibir_menu()

        opcao = input("Opcao: ").strip()

        if opcao == "1":
            carregar()
        elif opcao == "2":
            listar()
        elif opcao == "3":
            buscar()
        elif opcao == "4":
            ordenar()
        elif opcao == "5":
            estatisticas()
        elif opcao == "6":
            pior_conectividade()
        elif opcao == "7":
            melhor_conectividade()
        elif opcao == "8":
            exibir_historico()
        elif opcao == "9":
            processar_fila()
        elif opcao == "0":
            print("\nEncerrando GeoConnect.")
            try:
                with open("geoconnect.log", "w", encoding="utf-8") as f:
                    f.write("LOG DE EXECUCAO - GEOCONNECT\n")
                    f.write("=" * 40 + "\n")
                    for entrada in log:
                        f.write(entrada + "\n")
                print("Log salvo em geoconnect.log")
            except Exception as e:
                print(f"Nao foi possivel salvar o log: {e}")
            break
        else:
            print("Opcao invalida.")
            pausar()


if __name__ == "__main__":
    main()
