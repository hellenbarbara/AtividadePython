#ler os numeros inteiros
a= int(input('Digite o primeiro valor '))
b=int(input('Digite o segundo valor '))
c=int(input('Digite o terceiro valor '))


menor = a

# Verifica se b é menor
if b < c and b < a:
    menor = b

# Verifica se c é menor
if c <= b and c < a:
    menor = c

#  resultado na tela 
print(f"O menor número digitado foi {menor}")