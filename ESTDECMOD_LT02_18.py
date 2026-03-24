a: int = 0;
b: int = 0;

def calcDif():
  res: int = 0;
  if a >= b:
    res = a - b;
  else:
    res = b - a;
  print(f"Resultado: {res}");

def main():
  global a, b;
  a = int(input("Insira o primeiro valor: "));
  b = int(input("Insira o segundo valor: "));
  
  calcDif();

if __name__ == "__main__":
  main();