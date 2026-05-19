#print('\033[0;33;44mOlá, Mundo!\033[m')

#style (letra) 0(padrão), 1(bold), 4(underline), 7(inverte)

#text (cor) 30(branco), 31(vermelho), 32(verde), 33(amarelo),
#34(azul), 35(roxo), 36(ciano), 37(cinza)

#background (fundo) 40(branco), 41(vermelho), 42(verde), 43(amarelo)
#44(azul), 45(roxo), 46(ciano), 47(cinza)

#a = 3
#b = 5
#print('Os valores são \033[32m{}\033[m e \033[31m{}\033[m!!'.format(a, b))

nome = 'Guanabara'
cores = {'limpa':'\033[m',
         'azul':'\033[34:',
         'amarelo':'\033[33m',
         'pretoeBranco':'\033[7;30m'}

print('Olá! Muito prazer em te conhecer, {}{}{}!!!'.format(cores['azul'], nome, cores['limpa']))