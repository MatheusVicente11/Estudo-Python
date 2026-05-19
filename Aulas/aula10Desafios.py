#28

#import random
#print('PC: Irei pensar em um número de 0 a 5 tente adivinha-lo para ganhar o jogo!!!')
#n = int(input('Digite um número entre 0 a 5 para tentar adivinhar qual número o computador escolheu: '))
#aleatório = random.randint(0, 5)
#if n == aleatório:
#    print('Parabéns o número escolhido por você: {} é igual ao da máquina'.format(n))
#else:
#    print('Que Pena! O número escolhido pela máquina era: {}'.format(aleatório))
#print('--- Fim do jogo ---')

#29

#v = float(input('Digite a velocida ao qual o carro passou: '))
#multa = (v - 80) * 7
#if v > 80:
#    print('Você foi multado pelo excesso de velocidade, e terá que pagar: {}R$'.format(multa))
#else:
#    print('Velocidade dentro dos padrões exigidos!!')

#30
#numero = int(input('Digite um número inteiro: '))
#par = numero % 2 

#if par == 0:
#    print('O número é par!')
#else:
#    print('O número é impar!')

#31
#km = int(input('Digite a distãncia em km percorrida: '))
#preco1 = km * 0.50
#preco2 = km * 0.45

#if km <= 200:
#    print('O preço das viagens de até 200km é de 0,50 como você percorreu {} terá que pagar {} '.format(km, preco1))
#else:
#    print('O preço das viagens acima de 200km é de 0,45 como você percorreu {} terá que pagar {}'.format(km, preco2))

#32
#ano = int(input('Digite algum ano que deseja analisar: '))
#if ano % 4 == 0 and ano % 100 != 0 or ano % 400 == 0:
#    print('O ano {} é BISSEXTO'.format(ano))
#else:
#    print('O ano {} Não é BISSEXTO'.format(ano))

#33
#n1 = float(input('Digite o Primeiro número: '))
#n2 = float(input('Digite o Segundo número: '))
#n3 = float(input('Digite o Terceiro número: '))

# Verificando quem é o menor
#menor = n1
#if n2 < n1 and n2 < n3:
#    menor = n2
#if n3 < n1 and n3 < n2:
#    menor = n3
# Verificando quem é o maior
#maior = n1
#if n2 > n1 and n2 > n3:
#    maior = n2
#if n3 > n1 and n3 > n2:
#    maior = n3
#print('O menor valor digitado foi {}'.format(menor))
#print('O maior valor digitado foi {}'.format(maior))

#34

#pag = float(input('Digite o seu atual sálario: '))
#if pag >= 1250:
#    aumento10 = pag * 0.10
#    final10 = pag + aumento10
#    print('O seu novo sálario é de {}R$'.format(final10))
#else:
#    aumento15 = pag * 0.15
#    final15 = pag + aumento15
#    print('O seu novo sálario é de {}R$ '.format(final15))

#35

#r1 = float(input('Digite o primeiro segmento: '))
#r2 = float(input('Digite o segundo segmento: '))
#r3 = float(input('Digite o terceiro segmento: '))

#if r1 < r2 + r3 and r2 < r1 + r3 and r3 < r1 + r2:
#    print('Ao segmentos acima podem formar um triângulo')
#else:
#    print('Os segmentos não podem formar um triângulo um triângulo')