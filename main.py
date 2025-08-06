class Carro:
    def __init__(self, cor="preto", marca="Genérica", modelo="Modelo X", ano=2020, velocidade_atual=0):
        self.cor = cor
        self.marca = marca
        self.modelo = modelo
        self.ano = ano
        self.velocidade_atual = velocidade_atual

    def acelerar(self, aumento):
        self.velocidade_atual += aumento
        print(f"O carro acelerou para {self.velocidade_atual} km/h.")

    def frear(self, reducao):
        self.velocidade_atual = max(0, self.velocidade_atual - reducao)
        print(f"O carro reduziu para {self.velocidade_atual} km/h.")

    def reabastecer(self):
        print("O carro foi reabastecido.")


meu_carro = Carro("vermelho", "Toyota", "Corolla", 2022, 0)
meu_carro.acelerar(30)
meu_carro.frear(10)
meu_carro.reabastecer()


