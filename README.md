# GeoConnect – Sistema de Análise de Inclusão Digital e Conectividade

## Integrantes do Grupo

Eric Koigim, 563290
Henrique Farah, 563323
Pedro Gomes, 563191
Piettra Boschini, 562538
Raul Laguna, 562684

---

## Descrição do Projeto

O *GeoConnect* é um sistema de terminal desenvolvido em Python que analisa dados reais de conectividade de municípios brasileiros. O sistema permite identificar desigualdades no acesso à internet, municípios em situação de exclusão digital, e comparar indicadores de cobertura e velocidade entre regiões do Brasil.

O projeto demonstra, na prática, o funcionamento de estruturas de dados clássicas (lista ligada, pilha e fila) e algoritmos fundamentais (busca linear, busca binária e Merge Sort), aplicados a um problema real e relevante.

---

## Objetivo

Desenvolver uma aplicação funcional em Python que:

- Carregue e armazene dados de conectividade municipal em uma *Lista Ligada*
- Permita busca eficiente por município usando *Busca Linear* e *Busca Binária*
- Ordene os dados por múltiplos critérios usando *Merge Sort*
- Mantenha um histórico de consultas em uma *Pilha* (LIFO)
- Simule uma fila de análises pendentes usando uma *Fila* (FIFO)
- Apresente estatísticas e evidencie desigualdades de conectividade entre regiões

---

## Tema Escolhido

*Telecomunicações e Conectividade Remota*

O acesso à internet é reconhecido pela ONU como direito humano essencial. O Brasil ainda apresenta profundas desigualdades de conectividade entre municípios urbanos e rurais, entre regiões ricas e pobres. Este projeto utiliza dados de cobertura 4G, penetração de fibra óptica e velocidade média de conexão para mapear e analisar esse problema.

---

## Fonte dos Dados

Os dados do arquivo data/conectividade.csv foram construídos com base em:

| Fonte | Dados Utilizados |
|-------|-----------------|
| *ANATEL* – Painel de Dados SCM (Serviço de Comunicação Multimídia) | Cobertura 4G, presença de fibra óptica e número de operadoras por município |
| *IBGE* – Estimativas Populacionais 2022 | Código IBGE e população dos municípios |
| **CGI.br/NIC.br** – TIC Domicílios 2023 | Referência para velocidades médias regionais |

*Como acessar os dados reais:*
- ANATEL: https://informacoes.anatel.gov.br/paineis/outorga-e-licenciamento/scm
- IBGE: https://www.ibge.gov.br/estatisticas/sociais/populacao
- CGI.br: https://cetic.br/pt/pesquisa/domicilios/

---

## Estruturas de Dados Implementadas

### Lista Ligada (estruturas/lista_ligada.py)

Implementação manual de lista ligada simples com nós encadeados.


[Município A] → [Município B] → [Município C] → None
     ↑
  cabeca


- *Uso no projeto:* estrutura principal de armazenamento dos municípios lidos do CSV
- *Operações:* inserir_no_fim O(1)/O(n), remover O(n), iterar O(n)
- *Por que usar:* tamanho dinâmico, ideal quando não se conhece antecipadamente o total de registros

---

### Pilha (estruturas/pilha.py)

Implementação manual de pilha com princípio LIFO (Last In, First Out).


  A pilha armazena o histórico de operações da sessão em ordem cronológica inversa: o topo sempre contém a ação mais recente. No exemplo, a última operação foi uma busca por Manaus às 10:42:31, abaixo dela está uma consulta de estatísticas às 10:41:15, e na base da pilha o registro mais antigo indica que os dados foram carregados às 10:39:02. A cada nova ação do usuário, um novo item é empilhado no topo.


- *Uso no projeto:* armazena o histórico de consultas realizadas pelo usuário
- *Operações:* empilhar O(1), desempilhar O(1), consultar topo O(1)
- *Por que usar:* o histórico é naturalmente LIFO — a última ação é a primeira exibida

---

### Fila (estruturas/fila.py)

Implementação manual de fila com dois ponteiros, princípio FIFO (First In, First Out).


FRENTE →  [Município X] → [Município Y] → [Município Z]  ← TRASEIRA
           (próximo a sair)                 (último a entrar)


- *Uso no projeto:* fila de municípios aguardando análise detalhada de conectividade
- *Operações:* enfileirar O(1), desenfileirar O(1) com dois ponteiros
- *Por que usar:* o processamento é ordenado por chegada — primeiro a entrar, primeiro a ser analisado

---

## Algoritmos Implementados

### Busca Linear (algoritmos/busca.py)

python
# Percorre a lista nó a nó até encontrar o município pelo nome
for municipio in lista_ligada:
    if municipio.nome.lower() == termo:
        return municipio


- *Complexidade:* O(n)
- *Quando usar:* dados não ordenados, listas pequenas
- *No projeto:* busca padrão quando os dados não estão ordenados

---

### Busca Binária (algoritmos/busca.py)

python
# Divide o espaço de busca pela metade a cada iteração
while inicio <= fim:
    meio = (inicio + fim) // 2
    if lista[meio].nome.lower() == termo: return lista[meio]
    elif lista[meio].nome.lower() < termo: inicio = meio + 1
    else: fim = meio - 1


- *Complexidade:* O(log n)
- *Pré-requisito:* lista ordenada
- *Ganho:* em 1.000 municípios, a linear faz até 1.000 comparações; a binária faz até *10*

---

### Merge Sort (algoritmos/ordenacao.py)

Divisão e conquista em três etapas:


DIVIDIR:   [A, C, B, D] → [A, C] + [B, D]
CONQUISTAR:[A, C] → [A, C]  |  [B, D] → [B, D]
COMBINAR:  [A, C] + [B, D] → [A, B, C, D]


- *Complexidade:* O(n log n) em *todos* os casos
- *Estabilidade:* estável (elementos iguais mantêm ordem relativa)
- *No projeto:* ordenação por nome, cobertura, velocidade, população e índice composto

---

## Bibliotecas Utilizadas

| Biblioteca | Tipo | Uso |
|------------|------|-----|
| csv | Padrão Python | Leitura do arquivo de dados |
| os | Padrão Python | Manipulação de caminhos, limpeza de tela |
| sys | Padrão Python | Encerramento controlado |
| logging | Padrão Python | Registro de logs em arquivo |
| datetime | Padrão Python | Timestamps no histórico |

> *Nenhuma biblioteca externa é necessária.* 

---

## Funcionamento do Sistema


O main.py é o ponto de entrada da aplicação, exibindo um menu interativo e mantendo o estado global da sessão em memória. Ao iniciar, ele chama o utils/csv_loader.py, que lê o arquivo data/conectividade.csv e transforma cada linha em um objeto da classe Municipio, definida em modelos/municipio.py. Esses objetos são armazenados nas estruturas de dados implementadas manualmente em estruturas/, que incluem uma lista ligada, uma pilha e uma fila. Quando o usuário escolhe uma opção no menu, o main.py delega para algoritmos/busca.py ou algoritmos/ordenacao.py, que operam diretamente sobre essas estruturas para encontrar ou reordenar os municípios. Os resultados podem ainda passar pelo utils/estatisticas.py, que calcula métricas como médias e totais sobre os dados, antes de serem exibidos no terminal.



### Fluxo típico de uso:

1. Executar python main.py
2. *Opção 1:* Carregar o CSV → popula a lista ligada
3. *Opção 2:* Listar municípios com paginação
4. *Opção 4:* Ordenar por critério desejado (Merge Sort)
5. *Opção 3:* Buscar municípios (linear ou binária) e adicioná-los à fila
6. *Opção 9:* Processar fila de análises com classificação automática
7. *Opção 5:* Ver estatísticas comparativas por região
8. *Opção 8:* Consultar histórico de ações (pilha)

---

## Estrutura de Pastas


projeto/
├── main.py                    ← Ponto de entrada, menu interativo
├── requirements.txt           ← Dependências (apenas stdlib)
├── README.md                  ← Este documento
├── geoconnect.log             ← Gerado na execução (logs)
│
├── data/
│   └── conectividade.csv      ← Dados de 50 municípios brasileiros
│
├── estruturas/
│   ├── __init__.py
│   ├── lista_ligada.py        ← Lista ligada manual
│   ├── pilha.py               ← Pilha manual (LIFO)
│   └── fila.py                ← Fila manual (FIFO)
│
├── algoritmos/
│   ├── __init__.py
│   ├── busca.py               ← Busca linear e binária
│   └── ordenacao.py           ← Merge Sort
│
├── modelos/
│   ├── __init__.py
│   └── municipio.py           ← Classe Municipio (modelo de dados)
│
└── utils/
    ├── __init__.py
    ├── csv_loader.py          ← Carregamento e validação do CSV
    └── estatisticas.py        ← Cálculo e exibição de estatísticas


---

## Instruções de Execução

### Pré-requisitos

- Python 3.8 ou superior
- Nenhuma instalação adicional necessária

### Como executar

bash
# 1. Entre na pasta do projeto
cd projeto

# 2. Execute o sistema
python main.py


### Verificando a versão do Python

bash
python --version
# ou
python3 --version


### Em caso de erro de importação

Se receber erro de módulo não encontrado, certifique-se de executar
o main.py *a partir da pasta projeto/*, não de uma subpasta.

bash
# Correto:
cd projeto
python main.py

# Incorreto:
cd projeto/estruturas
python ../main.py   # vai falhar


---

## Demonstração das Estruturas

### Lista Ligada — inserção e iteração


CSV:  Porto Velho → Manaus → Belém → ...
       ↓
Lista: [Porto Velho] → [Manaus] → [Belém] → ... → None
        cabeca


### Pilha — histórico de consultas


Ação 1: Carregar dados    → empilha "[09:00] Dados carregados"
Ação 2: Buscar 'Manaus'   → empilha "[09:01] Busca por 'Manaus'"
Ação 3: Ver histórico     → desempilha e exibe (LIFO):
          1. [09:01] Busca por 'Manaus'    ← mais recente no topo
          2. [09:00] Dados carregados


### Fila — análise de municípios


Busca 'Eirunepé'    → enfileira  FILA: [Eirunepé]
Busca 'Maués'       → enfileira  FILA: [Eirunepé] → [Maués]
Processar fila      → desenfileira em ordem:
    1º analisado: Eirunepé  (FIFO — primeiro a entrar)
    2º analisado: Maués
