from restaurante import Restaurante

restaurante_praca = Restaurante('praça', 'gourmet')

restaurante_praca.receber_avaliacao('Roberto', 10)
restaurante_praca.receber_avaliacao('Renan', 8)
restaurante_praca.receber_avaliacao('Antonio', 2)

restaurante_praca.alternar_estado()

def main():
    Restaurante.listar_restaurantes()

if __name__ == '__main__':
    main()

