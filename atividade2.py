
import math

# Lê os valores
a = float(input("Digite o valor de a: "))
b = float(input("Digite o valor de b: "))
c = float(input("Digite o valor de c: "))

vTriangulo = True

if a < b:
    if b < c:
        print(a, b, c)
        vTriangulo = not (a + b < c)
    else:
        if a < c:
            print(a, c, b)
            vTriangulo = not (a + c < b)
        else:
            print(c, a, b)
            vTriangulo = not (c + a < b)
else:
    if b < c:
        if a < c:
            print(b, a, c)
            vTriangulo = not (b + a < c)
        else:
            print(b, c, a)
            vTriangulo = not (b + c < a)
    else:
        print(c, b, a)
        vTriangulo = not (c + b < a)

if vTriangulo:
    # Calculando a área do triângulo
    semiPerimetro = (a + b + c) / 2
    area = math.sqrt(semiPerimetro * ((semiPerimetro - a) * (semiPerimetro - b) * (semiPerimetro - c)))
    print(f"A área do triângulo é: {area:.2f}")
else:
    print("Os valores informados não formam um triângulo.")
