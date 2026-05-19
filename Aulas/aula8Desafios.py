#16
#from math import trunc
#n = float(input('Digite um número que não seja inteiro: '))
#print('O numero {} em sua porção inteira fica {}'.format(n, trunc(n)))

#17
#from math import sqrt, hypot
#catO = float(input('Digite o comprimento do cateto oposto: '))
#catA = float(input('Digite o comprimento do cateto Adjacente: '))
#hipotenusa = sqrt(catO ** 2 + catA ** 2)
#hipo2 = hypot(catO, catA) #Outra maneira de calcular hipotenusa
#print('O comprimento da hipotenusa é: {:.2f} '.format(hipo2))

#18
#import math
#angulo = float(input('Digite o ângulo que você deseja: '))
#seno = math.sin(math.radians(angulo))
#print('O ângulo de {} tem o SENO de {:.2f}'.format(angulo, seno))
#cosseno = math.cos(math.radians(angulo))
#print('O ângulo de {} tem o COSSENO de {:.2f}'.format(angulo, cosseno))
#tangente = math.tan(math.radians(angulo))
#print('O ângulo de {} tem a TANGENTE de {:.2f}'.format(angulo, tangente))

#19
#from random import choice
#n1 = str(input('Primeiro aluno: '))
#n2 = str(input('Segundo aluno: '))
#n3 = str(input('Terceiro aluno: '))
#n4 = str(input('Quarto aluno: '))
#lista = [n1, n2, n3, n4] #no python uma lista fica entre colchetes
#escolhido = choice(lista)
#print('O aluno escolhido foi {}'.format(escolhido))

#20
#from random import shuffle
#aluno1 = str(input('Primeiro aluno: '))
#aluno2 = str(input('Segundo aluno: '))
#aluno3 = str(input('Terceiro aluno: '))
#aluno4 = str(input('Quarto aluno: '))
#lista = [aluno1, aluno2, aluno3, aluno4]
#shuffle(lista)
#print('A ordem dos alunos será: ')
#print(lista)

#21
#import pygame
#pygame.init()
#pygame.mixer.music.load('ex21.mp3')
#pygame.mixer.music.play()
#pygame.event.wait()
