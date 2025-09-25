from random import randint
computador = randint(0, 10)

print('Sou seu computador. Adivinhe de (0 a 10) qual numero estou pensando.')
acertou = False
palpites = 0

while not acertou:
    jogador = int(input('Qual é o seu palpite? '))
    palpites +=1
    if jogador == computador:
        acertou = True
    else:
        if jogador < computador:
            print('Mais... Tente mais uma vez. ')
        elif jogador > computador:
            print('Menos... Tente mais uma vez.')
print(f'Parabéns você acertou com {palpites} tentativas! ')
    






