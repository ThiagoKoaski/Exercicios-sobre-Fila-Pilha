class Pilha:

    def __init__ (self):
        self.__pilha = []
    
    def push (self, nome):
        self.__pilha.append(nome)

    def pop (self):
        self.__pilha.pop()
    
    def imprimir (self):
        print(f"Nomes: {self.__pilha}")
        
    def topo (self):
        aux = self.__pilha.pop(0)
        print (aux)
        self.__pilha.append(aux)
    
    def excluir_topo (self):
        if self.__pilha:
            remover = self.pop()
        print (f"Nome excluido do topo: {remover}")

    def inverter (self):
        self.__pilha.reverse()
        for item in self.__pilha:
            print (item)
    

if __name__ == "__main__":
    p = Pilha()

    menu = "\n1-Add\n2-Imprimir Topo\n3-Excluir Topo\n4-Imprimir tudo\n5-Inverter\n0 para sair\n"
while True:
    op = int(input(menu))
    if op == 1:
        p.push( input("Digite um nome: "))
    elif op == 2:
        p.topo()
    elif op == 3:
        p.excluir_topo()
    elif op == 4:
        p.imprimir()
    elif op == 5:
        p.inverter()
    else:
        break