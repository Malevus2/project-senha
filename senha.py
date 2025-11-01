class senha:
    dic = {}
    def __init__(self ,senha1):
        self.senha1 = senha1

    def CadastrarSenha(self):
        self.dic[self.senha1] = {"Senha digitada": self.senha1}
    
    def listarSenha (self,senha1):
        try:
            senhaencontrada = self.dic [senha1]
        except(KeyError):
            print()
        else:
            return (senhaencontrada)