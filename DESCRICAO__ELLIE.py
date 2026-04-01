class PersonagemTLOU:
    def __init__(self, nome, idade, especialidade, status_imunidade):
        self.nome = nome
        self.idade = idade
        self.especialidade = especialidade
        self.imune = status_imunidade

    def descrever(self):
        status = "Sim" if self.imune else "Não"
        print(f"--- Ficha de Personagem: {self.nome} ---")
        print(f"Idade aproximada: {self.idade} anos")
        print(f"Habilidade principal: {self.especialidade}")
        print(f"Imunidade ao Cordyceps: {status}")
        print("-" * 35)

# Criando instâncias da Ellie em momentos diferentes da saga
ellie_pt1 = PersonagemTLOU(
    nome="Ellie Williams (Part I)", 
    idade=14, 
    especialidade="Sobrevivência e Piadas Ruins", 
    status_imunidade=True
)

ellie_pt2 = PersonagemTLOU(
    nome="Ellie Williams (Part II)", 
    idade=19, 
    especialidade="Combate furtivo e Violão", 
    status_imunidade=True
)

# Exibindo os dados
ellie_pt1.descrever()
ellie_pt2.descrever()