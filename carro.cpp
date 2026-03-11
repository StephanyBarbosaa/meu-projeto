#include <iostream>
#include <string>
using namespace std;

// Definição da classe ClassCarro
// Uma classe é como uma "planta baixa" de um objeto
class ClassCarro {

  public: // Membros públicos: acessíveis de fora da classe

    int aceleracao = 10;  // Valor de aceleração padrão
    string modelo;        // Atributo: nome do modelo do carro
    string cor;           // Atributo: cor do carro

    // Método que incrementa a velocidade com base no valor recebido
    void Faceleracao(int a) {

      // ✅ CORRETO: usamos diretamente o atributo privado da classe
      // Não redeclaramos a variável — só atualizamos seu valor
      // O valor acumula a cada chamada (5 → 10 → 15...)
      velocidadeInstantanea = velocidadeInstantanea + a;

      cout << "\nVelocidade atual: " << velocidadeInstantanea << " km/h";
    }

  private: // Membros privados: só acessíveis dentro da classe

    // Começa em 0 e é atualizada pelo método Faceleracao
    // Sendo privada, ninguém de fora pode alterar diretamente
    int velocidadeInstantanea = 0;
};

int main() {

  ClassCarro carro; // Criamos um objeto (instância) da classe ClassCarro

  // Definindo os atributos do nosso objeto
  carro.modelo = "Onix";
  carro.cor    = "Prata";

  // Exibindo os dados do carro
  cout << "Carro: " << carro.modelo;
  cout << "\nCor:   " << carro.cor;

  int aa = 5; // Valor de incremento a cada aceleração

  // 1ª chamada: velocidade sai de 0 → 5
  carro.Faceleracao(aa);

  // 2ª chamada: velocidade sai de 5 → 10
  carro.Faceleracao(aa);

  cout << "\n";
  return 0;
}
