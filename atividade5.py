frase = str(input('Digite uma frase: '))
print(' Você digitou: {}'.format(frase))
#invertendo cada palavra
palavras = frase.split()
palavras_invertidas = [palavra[::-1] for palavra in palavras]
nova_frase = ' '.join(palavras_invertidas)
print('A frase que você digitou invertida fica: {}'.format(nova_frase))