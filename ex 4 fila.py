class Fila:

    def __init__ (self):
        self.__fila = []
    
    def push (self, num):
        self.__fila.append(int(num))

    def pop (self):
        self.__fila.pop(0)

    def imprimir_primeiro (self):
        if self.__fila:
            print (f"Primeiro inteiro: {self.__fila[0]}")
        else:
            print ("Vazia")
        
    def imprimir (self):
        if self.__fila:
            print (f"Todos os inteiros: {self.__fila}")
        else:
            print ("Vazia")

    def excluir (self):
        if self.__fila:
            self.__fila.clear()
            print ("Inteiros excluidos")
        else:
            print ("Vazia")

    def inverter (self):
        if self.__fila:
            self.__fila.reverse()
            print (f"Itens Invertidos {self.__fila}")
        else:
            print ("Vazia")

    def par_impar(self):
        if self.__fila:
            pares = []
            impares = []

            for num in self.__fila:
                if num % 2 == 0:
                    pares.append(num)
                else:
                    impares.append(num)

            print(f"Pares: {pares}")
            print(f"Ímpares: {impares}")
        else:
            print("Vazia")

    

if __name__ == "__main__":
    f = Fila()

    menu = "\n1-Add inteiro\n2-Excluir inteiro\n3-Imprimir Inteiro\n4-Imprimir todos\n5-Excluir todos\n6-Inverter e imprimir\n7-Impar ou par\n0-sair\n"
    while True:
        op=(int(input(menu)))
        if op == 1:
            f.push(int(input("Add Inteiro: ")))
        elif op == 2:
            f.pop()
        elif op == 3:
            f.imprimir_primeiro()
        elif op == 4:
            f.imprimir()
        elif op == 5:
            f.excluir()
        elif op == 6:
            f.inverter()
        elif op == 7:
            f.par_impar()
        elif op == 0:
            break


        