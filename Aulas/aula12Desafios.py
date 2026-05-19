#36

#valor = int(input('Qual é o valor da casa que dejesa comprar? '))
#salario = float(input('Qual o seu sálario por mês? '))
#parcela = int(input('Em quantos anos o sr,(sra) vai pagar: '))

#prestação = valor / (parcela * 12)

#barreira = salario * 0.30
#if prestação >= barreira:
#    print('Empréstimo negado pois a prestação passára de 30% do seu salário. ') 
#elif prestação < barreira:
#    print('Empréstimo aprovado, você pagára {} de {:.2f}R$ por mês '.format(parcela, prestação))

#37

#numero = int(input('Digite um número inteiro qualquer: '))
#print('Escolha conforme a lista abaixo qual tipo de conversão você deseja: ')
#conversão = int(input('1 - bináiro\n2 - octal\n3 - hexadecimal\n Sua escolha: '))

#if conversão == 1:
#    print('Método escolhido: ==== Binário ====')
#    print('{} convertido para BINÁRIO é igual a {}'.format(numero, bin(numero)[2:]))
#elif conversão == 2:
#    print('Método escolhido: ==== Octal ====')
#    print('{} convertido para OCTAL é igual a {}'.format(numero, oct(numero)[2:]))
#elif conversão == 3:
#    print('Método escolhido: ==== hexadecimal =====')
#    print('{} convertido para HEXADECIMAL é igual a {}'.format(numero, hex(numero)[2:]))
#else:
#    print('Digite uma opção válida!!!')

#38

#num1 = int(input('Digite o primeiro número: '))
#num2 = int(input('Digite o segundo número: '))

#if num1 > num2:
#    print('O número {} é maior que {} '.format(num1, num2))
#elif num2 > num1:
#    print('O número {} é maior que {} '.format(num2, num1))
#elif num1 == num2:
#    print('Os números {} e {} são iguais. '.format(num1, num2))
#else:
#    print('Digite um número válido!')

#39

#from datetime import date
#atual = date.today().year
#nasc = int(input('Digite o ano de seu nascimento: '))
#idade = atual - nasc
#print('Quem nasceu em {} tem {} anos em {}.'.format(nasc, idade, atual))
#if idade == 18:
#    print('Você tem que se alistar IMEDIATAMENTE!')
#elif idade < 18:
#    saldo =  18 - idade
#    print('Ainda faltam {} anos para o alistamento'.format(saldo))
#elif idade > 18:
#    saldo = idade - 18
#    print('Você já deveria ter se alistado há {} anos'.format(saldo))
    



#40

#nota1 = int(input('Digite a primeira nota: '))
#nota2 = int(input('Digite a segunda nota: '))
#media = (nota1 + nota2)/ 2

#if media >= 7:
#    print('APROVADO')
#elif media >= 5:
#    print('RECUPERAÇÃO')
#else:
#    print('REPROVADO')

#41

#from datetime import date
#ano = int(input('Digite o ano de nascimento: '))
#atual = date.today().year
#idade = atual - ano

#if idade > 20:
#    print('Sua categoria é MASTER')
#elif idade == 20:
#    print('Sua categoria é SENIOR')
#elif idade == 19:
#    print('Sua categoria é JUNIOR')
#elif idade >= 14:
#    print('Sua categoria é INFANTIL')
#else:
#    print('Sua categoria é MIRIM')

#42



#43

#peso = int(input('Digite o seu peso: '))
#altura = float(input('Digite a sua altura: '))
#imc = (altura * altura)/ peso 

#if imc > 40:
#    print('Obesidade Mórbida')
#elif imc >= 30:
#    print('Obesidade')
#elif imc >= 18.5:
#    print('Peso ideal')
#else:
#    print('Abaixo do peso ideal')

#44

#print('============ Formas de pagamento =============')
#print(' 1 - À vista dinheiro\cheque: 10% de desconto ')
#print(' 2 - À vista no cartão: 5% de desconto        ')
#print(' 3 - Em até 2x no cartão: preço normal        ')
#print(' 4 - 3x ou mais no cartão: 20% de juros       ')
#escolha = str(input('Qual o método de pagamento? : '))
#produto = float(input("Digite o valor do produto: "))

#if escolha == "1":
#    dezpor = produto * 0.10
#    final = dezpor - produto
#    print('O total da compra passou de {}R$, para {}R$ com o desconto! '.format(produto, final))
#elif escolha == "2":
#    carta = (produto * 0.05) - produto
#    print('O total da compra passou de {}R$, para {}R$ com o desconto!'.format(produto, carta))
#elif escolha == "3":
#    print('O total da compra ficou {}R$ !'.format(produto))
#elif escolha == "4":
#    jurubeba = (produto * 0.20) + produto
#    print('O total da compra passou de {}R$, para {}R$ !'.format(produto, jurubeba))
#else:
#    print('==== Digite uma opção de pagamento válida!!! ====')

#45

#import random 
#print('---- JOKENPÔ ----')
#print(' 1 = pedra ')
#print(' 2 = Papel ')
#print(' 3 = tesoura')
#maquina = random.randint(1, 3)
#jogador = int(input('Digite sua escolha: '))

#if jogador == maquina:
#    print('Você escolheu {} vs {} !!!'.format(jogador, maquina))
#    print('--- Empate ---')
#elif jogador == 1 and maquina == 3 or jogador == 3 and maquina  == 2 or jogador == 2 and maquina == 1:
#    print('Você escolheu {} vs {} !!!'.format(jogador, maquina))
#    print('--- Você Ganhou ---')
#else:
#    print('Você escolheu {} vs {} !!!'.format(jogador, maquina))
#    print('---- Você perdeu ----')

