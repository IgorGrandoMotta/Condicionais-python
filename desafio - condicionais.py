lado1 = float(input("Digite o menor lado do seu triângulo: "))
lado2 = float(input("Digite o lado médio do seu triângulo: "))
lado3 = float(input("Digite o maior lado do seu triângulo: "))
if (lado1 + lado2) > (lado3):
    if lado1 == lado2 == lado3:   print("Seu triângulo é equilatero.")    
    elif (lado1 == lado2) or (lado1 == lado3) or (lado2 == lado3):  print("Seu triângulo é isoóceles.")
    else: print("Seu triângulo é escaleno.")
if (lado3 ** 2 == (lado1 ** 2 + lado2 ** 2)):   
    print("Esse é um triângulo retangulo.")
