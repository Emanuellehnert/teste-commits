import random

def jogo_adivinhacao():
    # O computador escolhe um número aleatório entre 1 e 100
    numero_secreto = random.randint(1, 100)
    tentativas = 0
    acertou = False

    print("Bem-vindo ao jogo de adivinhação!")
    print("Eu escolhi um número entre 1 e 100, tente adivinhar.")

    while not acertou:
        # Solicita ao jogador uma tentativa
        palpite = input("Digite seu palpite: ")

        # Verifica se o palpite é um número válido
        if not palpite.isdigit():
            print("Por favor, digite um número válido!")
            continue

        palpite = int(palpite)
        tentativas += 1

        # Verifica se o palpite está correto
        if palpite < numero_secreto:
            print("O número secreto é maior! Tente novamente.")
        elif palpite > numero_secreto:
            print("O número secreto é menor! Tente novamente.")
        else:
            acertou = True
            print(f"Parabéns! Você acertou o número secreto {numero_secreto} em {tentativas} tentativas.")

# Chama a função para começar o jogo
jogo_adivinhacao()