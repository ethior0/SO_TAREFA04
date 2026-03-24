x: int = 0;

def calcDiv():
  if x % 2 == 0 and x % 3 == 0:
    print("É divisível por 2 e por 3");
  else:
    print("Não é divisível");

def main():
  global x;
  x = int(input("Insira um valor inteiro: "));
  
  calcDiv();

if __name__ == "__main__":
  main();