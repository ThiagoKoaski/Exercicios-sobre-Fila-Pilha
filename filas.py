class Fila:
    def __init__ (self):
        self.__fila = []
    
    def push (self, nome):
        self.__fila.append(nome)

    def pop (self):
        print (f"Nome excluído: {self.__fila[0]}")
        self.__fila.pop(0)
        
    def imprimir (self):
        if self.__fila:
            print (f"Fila completa: {self.__fila}")
        else:
            return "Vazia"
        
    def primeiro (self):
        if self.__fila:
            print (f"Primeiro da fila: {self.__fila[0]}")
        else:
            print ("Vazia")

if __name__ == "__main__":
    f = Fila()

    menu = ("\n1-Add\n2-Excluir\n3-Imprimir\n4-Primeiro da fila\n0-Sair\n")
    while True:
        op = int(input(menu))
        if op == 1:
            f.push(input("Add nome: "))
        elif op == 2:
            f.pop()
        elif op == 3:
            f.imprimir()
        elif op == 4:
            f.primeiro()
        elif op == 0:
            break
        

