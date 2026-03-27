class Aluno:
    def __init__(self, nome, idade):
        self.nome = nome
        self.idade = idade

    def to_dict(self):
        return {
            "nome": self.nome,
            "idade": self.idade
        }