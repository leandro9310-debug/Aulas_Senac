"""arquivo = open("C:/Users/leandro.ssantos57/OneDrive - SENAC - SP/Área de Trabalho/Curso de Python/Exercícios/Aula 7/produtos.csv", "r", encoding="utf-8")
conteudo = arquivo.read()
print(conteudo)
arquivo.close()
"""

with open ("C:/Users/leandro.ssantos57/OneDrive - SENAC - SP/Área de Trabalho/Curso de Python/Exercícios/Aula 7/email.txt", "w", encoding="utf-8") as arquivo:
    arquivo.write("agnaldo@mysticaproducoes.com.br"+"\nnadia@mysticaproducoes.com.br"+"\ngabi@mysticaproducoes.com.br")
    
arquivo = open("C:/Users/leandro.ssantos57/OneDrive - SENAC - SP/Área de Trabalho/Curso de Python/Exercícios/Aula 7/email.txt", "r", encoding="utf-8")
conteudo = arquivo.read()
print(conteudo)
arquivo.close()