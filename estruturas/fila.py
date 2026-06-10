class No:
    def __init__(self, dado):
        self.dado = dado
        self.proximo = None


class Fila:

    def __init__(self):
        self.frente = None    
        self.traseira = None  
        self.tamanho = 0

    def is_empty(self):
        return self.frente is None

    def enqueue(self, item):
        novo = No(item)
        if self.is_empty():
            self.frente = novo
            self.traseira = novo
        else:
            self.traseira.proximo = novo
            self.traseira = novo
        self.tamanho += 1

    def dequeue(self):
        if self.is_empty():
            raise IndexError("Fila vazia")
        item = self.frente.dado
        self.frente = self.frente.proximo
        if self.frente is None:
            self.traseira = None
        self.tamanho -= 1
        return item

    def front(self):
        if self.is_empty():
            return None
        return self.frente.dado

    def exibir(self):
        if self.is_empty():
            print("Fila vazia")
            return
        print(f"Fila com {self.tamanho} item(s) - frente primeiro:")
        atual = self.frente
        i = 1
        while atual:
            print(f"  {i}. {atual.dado}")
            atual = atual.proximo
            i += 1

    def __len__(self):
        return self.tamanho
