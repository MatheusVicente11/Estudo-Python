#if
#elif
#else

nome = str(input('Qual é seu nome? '))
if nome == 'Matheus':
    print('Que nome bonito!')
elif nome == 'Pedro' or nome == 'Gustavo' or nome == 'Enzo':
    print('Seu nome é bem popular no Brasil')
else:
    print('Seu nome é bem normal.')
print('Tenha um bom dia {}'.format(nome))