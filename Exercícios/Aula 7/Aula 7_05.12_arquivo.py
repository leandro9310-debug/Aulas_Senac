'Quando usamos o comando "with" no começo código não precisamos colocar o comando "arquivo.close()" para fechar a ação.'
with open ("C:/Users/leandro.ssantos57/OneDrive - SENAC - SP/Área de Trabalho/Curso de Python/Exercícios/Aula 7/nomes.txt", "w", encoding="utf-8") as arquivo:
# O comando "encoding="utf-8"" é o comando para deixar todos caractéres em padrão universal tanto no terminal quanto no arquivo final.
    arquivo.write("Maria Bethânia")

with open ("C:/Users/leandro.ssantos57/OneDrive - SENAC - SP/Área de Trabalho/Curso de Python/Exercícios/Aula 7/nomes.txt", "a", encoding="utf-8") as arquivo:
    arquivo.write("\nRihanna")
    # \n é o comandado para imprimirmos no terminal o texto que desejamos na linha de baixo.

arquivo = open("C:/Users/leandro.ssantos57/OneDrive - SENAC - SP/Área de Trabalho/Curso de Python/Exercícios/Aula 7/nomes.txt", "r", encoding="utf-8")
'para abrimos um arquivo de audio, imagem e PDF, após o "r", precisamos colocar um "b" de binário.'
conteudo = arquivo.read()
print(conteudo)
arquivo.close()
#

