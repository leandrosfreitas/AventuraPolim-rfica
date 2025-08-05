from personagem import Personagem
from inimigo import Inimigo


def jogo_de_turno():
    print("Bem-vindo ao jogo de turnos.")
    nome_heroi = input("\nQual o nome do héroi que você irá controlar: ")
    print(f'Você controlará {nome_heroi} contra o "Demogorgon".')

    heroi = Personagem(nome_heroi, 50, 10)
    monstro = Inimigo("Demogorgon", 40, 8)

    while heroi.vida > 0 and monstro.vida > 0:
        print("\n--- Turno do jogador ---")
        print('''
Escolha uma ação:
1 - Atacar
2 - Defender
3 - Usar habilidade especial
''')
        escolha = int(input("Digite o número da sua ação: "))

        if escolha == 1:
            dano = heroi.atacar()
            monstro.receber_dano(dano)
        elif escolha == 2:
            heroi.defender()
        elif escolha == 3:
            dano = heroi.usar_habilidade_especial()
            monstro.receber_dano(dano)
        else:
            print("Escolha inválida, você perdeu o turno.")

        if monstro.vida <= 0:
            break

        print("\n--- Turno do inimigo ---")
        acao_inimigo = monstro.agir()

        if acao_inimigo == "atacar":
            dano = monstro.atacar()
            heroi.receber_dano(dano)
        if acao_inimigo == "defender":
            monstro.defender()

    print("\n--- Fim do jogo ---")
    if monstro.vida <= 0:
        print(f'Parabéns {heroi.nome}, você venceu a batalha')
    else:
        print(f'{monstro.nome} venceu a batalha! Tente novamente.')

        
if __name__ == "__main__":
    jogo_de_turno()
