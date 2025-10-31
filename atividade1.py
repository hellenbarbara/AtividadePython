# Calculadora de idade em dias

idadeAnos = int(input("Digites anos você tem : "))
idadeMeses = int(input("Digite os meses que você tem : "))
idadeDias = int(input("Digite os dias que você tem : "))

 #Faz o Cálculo da idade total em dias
idadeTotalDias = (idadeAnos * 365) + (idadeMeses * 30) + idadeDias

  #  resultado na tela
print("  Sua Idade total em dias é  =", idadeTotalDias)
