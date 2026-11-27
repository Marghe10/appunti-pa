class Automobile:
    def __init__(self,t,m,c):
        self.targa=t
        self.modello=m
        self.colore=c

    def __hash__(self): #serve per poter usare automobile come nodo di un grafo
        return hash(self.targa) #significa che targa sarà l'identificativo di questo oggetto quando questo venisse inserito in un grafo