from controller import ControllerCadastro, ControllerLogin


while True:
    print("========== Menu ==========")
    decidir = int(input(
        "Digite 1 para cadastro\n" \
        "Digite 2 para Logar\n" \
        "Digite 3 para sair\n"))
    
    if decidir == 1:
        nome = input("Digite seu nome: ")
        email =  input("Digite seu Email: ")
        senha =  input("Digite sua senha: ")
        resultado = ControllerCadastro.cadastrar(nome, email, senha)

        if resultado == 2:
            print("-------------Tamanho do nome invalido, 3 - 50 caracteres.-------------")
        elif resultado == 3:
            print("-------------Tamanho do email invalido, 100 caracteres.-------------")
        elif resultado == 4:
            print("-------------Tamanho da senha invalido, 6 - 100 caracteres.-------------")
        elif resultado == 5:
            print("-------------Email já cadastrado.-------------")
        elif resultado == 6:
            print("-------------Erro interno do sistema.-------------")
        elif resultado == 1:
            print("-------------Cadastro realizado com sucesso.-------------")

    if decidir == 2:
        email =  input("Digite seu Email: ")
        senha =  input("Digite sua senha: ")
        usuario = ControllerLogin.login(email, senha)
        if not usuario:
            print("-------------Email e senha invalidos.-------------")
        else:
            print(f"-------------Login realizado com sucesso. Bem-vindo, {usuario['nome']}!-------------")

    else:
        break