#importar el elemento nodo
from s02t0101_linked_list import Node

#empezar una clase stack
class Stack:
    #constructor
    def __init__(self):
        self.top = None
        self.size = 0

    #verifica si esta vacia
    #si el satck esat vacio debe retonar
    #verdadero
    def is_empty(self):
        return self.size == 0

    #metodo push
    def push(self,data):
        new_node = Node(data)
        new_node,next = self.top
        self.top = new_node
        self.size += 1

    #metodo pop
    def pop(self):
        #si esta vacio el stack
        if self.is_empty():
            return None
        #tomo la referencia de el elemento pop
        popped_value = self.top.next
        self.top = self.top.next
        self.size -= 1
        return popped_value

    #peek()
    #la operacion peek nos permite
    #inspeccionar el elemento del top
    #sin retirarlo
    def peek(self):
        if self.is_empty():
            return None
        return self.top.data

    #borrando de la pila
    def clear(self):
        self.top=None
        self.size=0

    #retorna el tamaño de la pila
    def get_size (self):
        return self.size

    #imprima el stack
    current = self.top
    stack_values = []
    while current:
        stack_values.append(current.data)
        current = current.next 
    print (stack_values)    


#crear una funcion principal
def main():
    #creo el stack
    book_stack = Stack()
    #Agregar
    book_stack.push("investor coach")
    book_stack.push("vivir de las fibras")
    book_stack.push("pequeño cerdo capitalista")
    book_stack.push("money coach")
    book_stack.push("padre rico padre pobre")

    #orde para leer los libros
    print("para volverte un mestro")
    print("de las finanzas personales")
    print(" debes leer los libros en el siguiente orden: ")
    while not book_stack.is_empty():
        print(book_stack.pop())


#
if __name__ == "__main__":
    main()
