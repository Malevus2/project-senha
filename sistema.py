import senha as b
tentativas = 3
while tentativas > 0:
    print(" Seja bem-vindo ao nosso site! ")
    print("1- Cadastro")
    print("2- Login")
    print("3- sair")
    opcao = int(input("Selecione a opção que deseja: "))
    if opcao == 1:
        print("Crie sua senha sem numeros, por favor!")
        senha1= input("Digite a senha que será usada: ")
        user01 = b.senha(senha1)
        user01.CadastrarSenha()
        print("Senha Cadastrada!")
    elif opcao == 2:
        acesso = input(" Digite a senha criada: ")
        dadosSenhaEncontrado = user01.listarSenha(acesso)
        if acesso == senha1:
            print(" Seja bem-vindo!")
        else:
            tentativas -= 1
            print(f"Senha incorreta, você tem {tentativas} tentativas! Tente novamente.")
            if tentativas == 0:
                print(" Acesso negado. Tente novamente em um outro momento.")
                break
    elif opcao == 3:
        print(" Até a próxima!!")
        break