import aluno as b
while True:
    print("1- Cadastrar aluno ")
    print("2- Buscar aluno e a sua nota ")
    print("0- Sair")
    opcao = int(input(" Digite a opção que você quer: "))
    if (opcao == 1):
        nome = input(" Digite o nome do aluno: ")
        nota1 = int(input(" Digite a primeira nota: "))
        nota2 = int(input(" Digite a segunda nota: "))
        nota3 = int(input(" Digite a terceira nota: "))
        media = (nota1+nota2+nota3)/3
        user01 = b.aluno(nome,nota1,nota2,nota3,media)
        user01.CadastroAluno()
        print(" aluno cadastrado!!")
    elif opcao == 2:
        nomeBuscado = input(" Digite o nome do aluno que deseja buscar: ")
        dadosAlunoEncontrado = user01.ListarAluno(nomeBuscado)
        print(dadosAlunoEncontrado)
        if media >= 6:
           print(" Parabéns. Você passou de ano!")
        else:
            print(" Que pena, você perdeu de ano.") 
    elif opcao == 0:
        print(" Até a próxima!!")
        break

    