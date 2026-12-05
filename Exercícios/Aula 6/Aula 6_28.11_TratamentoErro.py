
#Importação de biblioteca quem imprime o resultado do sistem a operacional:
import os 
#Comando para limpar o terminal assim que terminar a operação:
os.system("cls")
#Comando que irá tratar Erro quando der erro
try:
    int(input("Digite um número: "))
#Comando que irá desempenhar uma função função casoa haja esse erro
except:
    print("Valor inválido!")
    