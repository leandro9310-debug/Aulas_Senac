import os 
os.system("cls")

def calculo (preco,desconto):
   novo_valor = preco - desconto
   return(novo_valor)

preco = float(input("Insira o valor para obtenção de desconto: "))

if preco  >= 1000:
  desconto = 0.10* preco
elif preco >= 750:
   desconto = 0.07 * preco
elif preco >= 200:
    desconto = 0.05 * preco

#No Python, casa decimal é separada por "." e milhar é separada por ",". Para que possamos realizar a conversão para o padrão brasileiro, ao em vez de colocarmos a ",", podmeos subistituir pelo "_".
#Para que possamos reconfigurar e alterar os sinais, precisamos fazer o seguinte comando:
texto_novo_preco = f"R${calculo (preco,desconto):_.2f}"
texto_novo_preco = texto_novo_preco.replace(".",",").replace("_",".")
print(f"Seu valor com o desconto ficou em: {texto_novo_preco}")