print("Calculadora para divisão")
#Comando que irá tratar Erro quando der erro
try:
    valor1=int(input("Insira o primeiro valor: "))
    valor2=int(input("Insira o segundo valor: "))
    print("\nSeu resultado é: {}".format(valor1/valor2))
#Comando que irá desempenhar uma função função casoa haja esse erro
except ZeroDivisionError:
    print("Não é possível dividir por zero!")
except:
    print("Valor inválido!")


'''Três aspas simples no início e no final do código, serve para que o Python ignore o código que está dentro delas, ou seja, não será executado.'''
