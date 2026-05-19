#22
#nome = str(input("Digite seu nome completo: ")).strip()
#print('Seu nome em maiúsculas é {}'.format(nome.upper()))
#print('Seu nome em minúsculas é {}'.format(nome.lower()))
#print('Seu nome tem o total de {} letras '.format(len(nome)-nome.count(' ')))
#print('Seu primeiro nome tem {} letras'.format(nome.find('')))

#23
#numero = int(input("Informe um número: "))
#u = numero // 1 % 10
#d = numero // 10 % 10
#c = numero // 100 % 10
#m = numero // 1000 % 10 
#print('Analisando o número {}'.format(numero))
#print('Unidade: {}'.format(u))
#print('Dezena: {}'.format(d))
#print('Centena: {}'.format(c))
#print('Milhar: {}'.format(m))

#24
#cidade = str(input('Em que cidade você nasceu? ')).strip() #strip retira os espaços vazios
#print(cidade[:5].upper() == 'SANTO')

#25
#nome = str(input('Digite seu nome: ')).strip()
#print('Nome tem Silva: {}'.format('SILVA' in nome.upper()))
#26
#frase = str(input('Digite uma frase: ')).strip().upper()
#print('A letra A aparece {} vezes na frase'.format(frase.count('A')))
#print('A primeira letra A apareceu na posição {}'.format(frase.find('A')+1))
#print('A última letra A apareceu na posição {}'.format(frase.rfind('A')+ 1))

#27
n = str(input('Digite seu nome Completo: ')).strip()
nome = n.split() #separa as frases
print('Muito prazer em te conhecer!')
print('Seu primeiro nome é {}'.format(nome[0]))
print('Seu último nome é {}'.format(nome[len(nome)-1]))