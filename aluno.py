class aluno:
    dic = {}
    def __init__(self,nome,nota1,nota2,nota3,media):
        self.nome = nome
        self.nota1 = nota1
        self.nota2 = nota2
        self.nota3 = nota3
        self.media = media
    def CadastroAluno(self):
        self.dic[self.nome] = {"Nome do Aluno": self.nome}, {"Primeira nota": self.nota1}, {"Segunda nota": self.nota2}, {"Terceira nota": self.nota3}, {"Média do Aluno": self.media}

    def ListarAluno(self,nome):
        try:
            nomeEncontrado = self.dic[nome]
        except (KeyError):
            print("Nome não encontrado")
        else:
            return nomeEncontrado
    #parte1 aluno
