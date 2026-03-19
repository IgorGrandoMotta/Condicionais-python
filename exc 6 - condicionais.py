usuario = input("Digite seu nome de usuário: ").lower()
senha = (input("Digite sua senha: "))
if usuario == "admin":  
    if senha == "1234": print("Acesso liberado!")
    else: print("Acesso negado.")
else:   print("Acesso negado.")