print("Você está em uma floresta e precisa escolher um caminho para seguir. Você pode escolher: esquerda ou direita.")
caminho = input("Qual caminho você deseja seguir, esquerda ou direita? (e/d)") .lower()
if caminho == "e":
    escolha = input("Você chegou ao rio Uruguai, deseja avançar ou retornar? (a/r)").lower()
    if escolha == "a":  print("Você chegou a uma vila segura, esta a salvo!")
    elif escolha == "r":    print("Você permanece perdido na floresta, SE FUDEU!")
elif caminho == "d":
    escolha = input("Você encontrou uma montanha, deseja subir ou retornar? (s/r)")
    if escolha == "s":  print("Você encontrou um tesouro, parabéns!")
    elif escolha == "r":    print("Você permanece perdido na floresta, SE FUDEU!")
