print('Bem-vindos ao Quiz de Programação!')

playing = input ('Você quer jogar? ').lower()

if playing != 'sim':
    quit()

print('Okay! Vamos jogar! :)')
score = 0

#Perguntas

#1
answer = input ('O que é Python? ').lower()
if answer ==  'uma linguagem de programação':
    print('Resposta certa!')
    score += 1
else:
    print('Resposta errada!')

#2
answer = input ('Qual é a extensão correta de arquivos Python? ').lower()
if answer ==  '.py':
    print('Resposta certa!')
    score += 1
else:
    print('Resposta errada!')

#3
answer = input ('Como você exibe "Olá Mundo!" na tela em Python? ').lower()
if answer ==  'print("Olá Mundo!")':
    print('Resposta certa!')
    score += 1
else:
    print('Resposta errada!')

#4
answer = input ('Qual símbolo é usado para começar um comentário em Python?? ').lower()
if answer ==  '#':
    print('Resposta certa!')
    score += 1
else:
    print('Resposta errada!')

#5
answer = input ('Qual comando é usado para criar uma função em Python? ').lower()
if answer ==  'def':
    print('Resposta certa!')
    score += 1
else:
    print('Resposta errada!')  

print('Sua pontuação no Quiz foi de '  + str((score)/5 * 100)+ '%')