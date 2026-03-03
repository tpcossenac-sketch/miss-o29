senha_fixa = "12345"
while True:
    senha_usuario = input("Digite a senha: ")
    if senha_usuario == senha_fixa:
        print("Acesso permitido.")
        break
    else:
        print("Senha incorreta! Tente novamente.")