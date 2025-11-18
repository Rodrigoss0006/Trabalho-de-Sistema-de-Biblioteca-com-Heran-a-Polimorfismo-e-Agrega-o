# ============================================================
# ARA0066 – Paradigmas de Linguagens de Programação em Python
# Trabalho Avaliativo: Sistema de Biblioteca (POO)
# Professor: Fausto Feitosa
# Aluno: Rodrigo Santos Silva
# Matrícula: 202502480245
# Versão do Python: 3.8+ (recomendado 3.10+)
# ============================================================

#classe base
class Personagem:
    def __init__(self, nome, elemento):
        self.nome = nome
        self.elemento = elemento

    def exibir_info(self):
        print(f"Personagem: {self.nome};Elemento: {self.elemento}")


#Primeira subclasse 
class DPS(Personagem):
    def __init__(self, nome, elemento, arma, habilidade):
        super().__init__(nome, elemento)
        self.arma = arma
        self.habilidade = habilidade

    def exibir_info(self):
        print(f"dps: {self.nome} ;Elemento: {self.elemento} ;Arma: {self.arma} ;Skill: {self.habilidade}")


#Segunda subclasse 
class Suporte(Personagem):
    def __init__(self, nome, elemento, arma, buff):
        super().__init__(nome, elemento)
        self.arma = arma
        self.buff = buff

    def exibir_info(self):
        print(f"Suport: {self.nome} ;Elemento: {self.elemento} ;Arma: {self.arma} ;Buff: {self.buff}")


#Terceira subclasse
class Curandeiro(Personagem):
    def __init__(self, nome, elemento, arma, cura):
        super().__init__(nome, elemento)
        self.arma = arma
        self.cura = cura

    def exibir_info(self):
        print(f"Healer: {self.nome};Elemento: {self.elemento} ;Arma: {self.arma} ;Cura: {self.cura}")


#Agregação
class Equipe:
    def __init__(self, nome):
        self.nome = nome
        self.personagens = []

    def adicionar(self, personagem):
        self.personagens.append(personagem)

    def remover(self, nome):
        for p in self.personagens:
            if p.nome.lower() == nome.lower():
                self.personagens.remove(p)
                print(f"{nome} removido da equipe.")
                return
        print(f"{nome} não encontrado.")

    def listar(self):
        print(f"\n Equipe: {self.nome}")
        print("/" * 100)
        for p in self.personagens:
            p.exibir_info() #<----polimorfismo
        print("/" * 100)


#teste
if __name__ == "__main__":
    equipe = Equipe("Personagens do genshin e devidas armas e habilidades")

    personagens = [
        DPS ("Xiao", "Anemo", "Lança", "vento lemniscático"),
        DPS ("Hutao", "Pyro", "Lança", "guia do além"),
        Suporte ("Bennett", "Pyro", "Espada", "sobrecarga de paixão"),
        Suporte ("Kazuha", "Anemo", "Espada", "Chihayaburu"),
        Curandeiro ("Barbara", "Hydro", "Catalisador", "que comece o espetáculo"),
        Curandeiro ("Jean", "Anemo", "Espada", "brisa de dandelion"),
        Suporte ("Furina", "hydro", "espada", "salon solitaire"),
        DPS ("Ayaka", "Cryo", "Espada", "Kamisato Art: Hyouka"),
        Suporte("Nilou", "hydro", "espada", "dança dos sete reinos"),
        Suporte("Escoffier", "Cryo", "lança", "culinária ao fogo baixo"),
    ]

    for p in personagens:
        equipe.adicionar(p)

    equipe.listar()

    equipe.remover("Hutao")

    equipe.listar()