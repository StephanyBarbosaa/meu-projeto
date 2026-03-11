# Em Python, classes também servem para criar "moldes" de objetos
# A sintaxe é diferente do C++, mas a lógica é a mesma

class ClassCarro:

    # __init__ é o "construtor" — executado automaticamente ao criar o objeto
    # É equivalente ao que você fazia definindo atributos em C++
    def __init__(self):
        self.aceleracao = 10        # Atributo público: aceleração padrão
        self.modelo     = ""        # Atributo público: modelo do carro
        self.cor        = ""        # Atributo público: cor do carro

        # Em Python, o "_" na frente indica que é "privado" (convenção)
        # Equivalente ao "private" do C++
        self._velocidade_instantanea = 0

    # Método de aceleração — recebe o incremento e atualiza a velocidade
    def Faceleracao(self, a):

        # ✅ Atualiza o atributo privado corretamente (sem redeclarar)
        # O valor acumula a cada chamada (5 → 10 → 15...)
        self._velocidade_instantanea = self._velocidade_instantanea + a

        print(f"\nVelocidade atual: {self._velocidade_instantanea} km/h")


# --- Programa principal ---
# Em Python não existe "main()" obrigatório como no C++
# mas é boa prática usar esse bloco if:
if __name__ == "__main__":

    carro = ClassCarro()  # Cria um objeto (instância) da classe

    # Definindo os atributos do objeto
    carro.modelo = "Onix"
    carro.cor    = "Prata"

    # Exibindo os dados do carro
    print(f"Carro: {carro.modelo}")
    print(f"Cor:   {carro.cor}")

    aa = 5  # Valor de incremento a cada aceleração

    # 1ª chamada: velocidade sai de 0 → 5
    carro.Faceleracao(aa)

    # 2ª chamada: velocidade sai de 5 → 10
    carro.Faceleracao(aa)

    print()
