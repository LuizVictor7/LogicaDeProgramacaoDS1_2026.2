# TODO: Implemente a escrita dos 3 softwares no arquivo
nome_arquivo = "meus_softwares.txt"

# Escreva a lógica com with open(...)
with open(nome_arquivo, "a", encoding="utf-8") as arquivo:
    for n in range(3):
        texto= str(input("Digite um nome de software: "))
        arquivo.write(f" {texto} \n")
print("texto escrito com sucesso.")