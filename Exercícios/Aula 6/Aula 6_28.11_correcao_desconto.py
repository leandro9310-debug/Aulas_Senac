def desconto(valor):
    if valor  >= 1000:
        resultado = (1-0.1) * valor
    elif valor >= 750:
        resultado = (1-0.07) * valor
    elif valor >= 200:
        resultado = (1-0.02) * valor
    else:
        resultado = valor
    return resultado

import os
valor = float(input("Insira o valor da compra: "))
print (f"Valor com desconto aplicado: {desconto(valor):.2f}")
