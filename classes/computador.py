import random
from classes.jogador import Jogador

class Computador(Jogador):
    def __init__(self):
        super().__init__()
    def escolher(self):
        opcoes = ["pedra", "papel", "tesoura"]
        self.escolha = random.choice(opcoes)
        return self.escolha