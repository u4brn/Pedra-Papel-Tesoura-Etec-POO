from classes.jogo import Jogo

def main():
    jogo = Jogo()
    while True:
        print("\n=== pedra, papel e tesoura ===")
        print("1 - pedra")
        print("2 - papel")
        print("3 - tesoura")
        print("0 - sair")
        escolha = input("\nescolha uma opção: ")
        if escolha == "0":
            print("encerrando o jogo...")
            break
        opcoes = {"1": "pedra", "2": "papel", "3": "tesoura"}
        if escolha not in opcoes:
            print("opção inválida")
            continue
        resultado = jogo.jogar(opcoes[escolha])

        print(f"\njogador: {jogo.jogador.escolha}")
        print(f"computador: {jogo.computador.escolha}")
        print(f"\n{resultado}")

        print("\n=== placar ===")
        print(f"jogador: {jogo.jogador.pontos}")
        print(f"computador: {jogo.computador.pontos}")
if __name__ == "__main__":
    main()