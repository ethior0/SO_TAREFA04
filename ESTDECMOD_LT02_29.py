def calcInv(t, val):
  novoValor: float = 0;

  if t == 1:
    novoValor = (val * 1.03);
    print(f"R$ {novoValor:.2f}");
  elif t == 2:
    novoValor = (val * 1.05)
    print(f"R$ {novoValor:.2f}");
  else:
    print("Tipo inválido!");

def main():
  tipo: int = 0;
  valor: float = 0

  tipo = int(input("Insira o tipo de investimento (1 = poupança e 2 = renda fixa): "));
  valor = float(input("Insira o valor do investimento: "));
  
  calcInv(tipo, valor);

if __name__ == "__main__":
  main();