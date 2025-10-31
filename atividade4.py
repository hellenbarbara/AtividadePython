# Função para saber se é primo
def primo(n):
    if n <= 1:
        return False
    for i in range(2, n):
        if n % i == 0:
            return False
    return True

# Mostrar todos os primos de 1 a 100
for num in range(1, 101):
    if primo(num):
        print(num)

