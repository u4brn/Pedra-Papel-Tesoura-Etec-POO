from classes.jogador import Jogador
from classes.computador import Computador

class Jogo:
    def __init__(self):
        self.jogador = Jogador()
        self.computador = Computador()
    def jogar(self, escolha):
        opcoes = ["pedra", "papel", "tesoura"]
        if escolha not in opcoes:
            raise ValueError("escolha inválida")
        self.jogador.escolher(escolha)
        self.computador.escolher()
        return self.determinar_vencedor()
    def determinar_vencedor(self):
        jogador = self.jogador.escolha
        computador = self.computador.escolha
        if jogador == computador:
            return "empate"
        elif (jogador == "pedra" and computador == "tesoura") or (jogador == "papel" and computador == "pedra") or (jogador == "tesoura" and computador == "papel"):
            self.jogador.adicionar_ponto()
            return "jogador venceu!"
        else:
            self.computador.adicionar_ponto()
            return "computador venceu!"
    def reiniciar_jogo(self):
        self.jogador.reiniciar_pontos()
        self.computador.reiniciar_pontos()