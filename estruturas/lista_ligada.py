class Node:
    def __init__(self, data):
        self.data = data      
        self.next = None      


class LinkedList:

    def __init__(self):
        self.head = None    
        self.size = 0       

    def is_empty(self):
        return self.head is None

    def insert_at_start(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node
        self.size += 1

    def insert_at_end(self, data):
        new_node = Node(data)
        if self.is_empty():
            self.head = new_node
        else:
            current = self.head
            while current.next:
                current = current.next
            current.next = new_node
        self.size += 1

    def display(self):
        if self.is_empty():
            print("Lista vazia")
            return
        current = self.head
        while current:
            print(current.data)
            current = current.next

    def to_list(self):
        result = []
        current = self.head
        while current:
            result.append(current.data)
            current = current.next
        return result

    def from_list(self, python_list):
        self.head = None
        self.size = 0
        for item in python_list:
            self.insert_at_end(item)

    def __len__(self):
        return self.size

    def __iter__(self):
        current = self.head
        while current:
            yield current.data
            current = current.next
