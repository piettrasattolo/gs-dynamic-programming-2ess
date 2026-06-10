class Pilha:

    def __init__(self):
        self.dados = [] 

    def is_empty(self):
        return len(self.dados) == 0

    def push(self, item):
        self.dados.append(item)

    def pop(self):
        if self.is_empty():
            raise IndexError("Pilha vazia")
        return self.dados.pop()

    def peek(self):
        if self.is_empty():
            return None
        return self.dados[-1]

    def tamanho(self):
        return len(self.dados)

    def exibir(self):
        if self.is_empty():
            print("Pilha vazia")
            return
        print(f"Pilha com {self.tamanho()} item(s) - topo primeiro:")
        for i, item in enumerate(reversed(self.dados)):
            print(f"  {i + 1}. {item}")
