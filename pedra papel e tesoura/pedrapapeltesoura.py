from random import choice
from time import sleep
lista = ['pedra', 'papel', 'tesoura']
print('-=' * 20)
print('Vamos jogar Pedra, Papel e Tesoura...')
print('-=' * 20)
jogador = input('Escolha: ').lower()
computador = choice(lista)
print('PROCESSANDO...')
sleep(2)
print(f'Jogador: {jogador}')
print(f'Computador: {computador}')
if jogador == computador:
    print('Empate!')
elif (jogador == 'pedra' and computador == 'tesoura') or \
     (jogador == 'tesoura' and computador == 'papel') or \
     (jogador == 'papel' and computador == 'pedra'):
    print('Você venceu!')
else:
    print('Você perdeu!')
