from avaliacao import Avaliacao

class Restaurante():
    restaurantes = []
    def __init__(self, nome, categoria):
        self._nome = nome.title()
        self._categoria = categoria.upper()
        self._ativo = False # o underscore indica que o atributo nao pode ser alterado fora da classe
        self._avaliacao = []
        Restaurante.restaurantes.append(self)

    
    def __str__(self):
        return f'{self._nome} | {self._categoria}'

    @classmethod # converte uma função para classe de metodo
    def listar_restaurantes(cls):
        print(f'{'Nome Restaurante'.ljust(25)} | {'Categoria'.ljust(25)} | {'Status'.ljust(25)} | {'Avaliações'.ljust(25)} ')
        for restaurante in cls.restaurantes:
            print(f'{restaurante._nome.ljust(25)} | {restaurante._categoria.ljust(25)} | {restaurante.ativo.ljust(25)} | {restaurante.media_avaliacao.ljust(25)}')
            

    @property # te da a capacidade de personalizar como os atributos são lidos
    def ativo(self):
        return '☑' if self._ativo else '☐'

    def alternar_estado(self): # permite alterar o status do restaurante
        self._ativo = not self._ativo

    def receber_avaliacao(self, cliente, nota):
        avaliacao = Avaliacao(cliente, nota)
        self._avaliacao.append(avaliacao)

    @property   
    def media_avaliacao(self):
        if not self._avaliacao:
            return 0
        soma = sum(avaliacao._nota for avaliacao in self._avaliacao)
        quantidade_notas = len(self._avaliacao)
        media = str(round(soma / quantidade_notas, 1))
        return media  