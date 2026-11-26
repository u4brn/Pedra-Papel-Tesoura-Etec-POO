class Jogador:
    def __init__(self):
        self.pontos = 0
        self.escolha = None
    def escolher(self, escolha):
        self.escolha = escolha
    def adicionar_ponto(self):
        self.pontos += 1
    def reiniciar_pontos(self):
        self.pontos = 0
    def mostrar_pontos(self):
        print(f"jogador: {self.pontos}")