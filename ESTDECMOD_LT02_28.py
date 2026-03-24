def calcNovoPreco(p, m):
  res: float = 0;

  if m < 500 and p < 30:
    res = p * 1.1;
  elif m >= 500 and m < 1000 and p >= 30 and p < 80:
    res = p * 1.15;
  elif m >= 1000 and p >= 80:
    res = p * 0.95;
  else:
    res = p;

  print(f"Valor do preço novo: R$ {res:.2f}");

def main():
  preco: float = 0;
  media: float = 0;
  
  preco = float(input("Insira o valor do preço atual: "));
  media = float(input("Insira o valor da média mensal: "));
  
  calcNovoPreco(preco, media);

if __name__ == "__main__":
  main();