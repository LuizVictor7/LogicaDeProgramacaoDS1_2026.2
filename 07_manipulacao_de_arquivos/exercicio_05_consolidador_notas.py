"""
EXERCÍCIO 05: Consolidador de Notas em Arquivo
Disciplina: Lógica de Programação com Python

ENUNCIADO:
Leia a nota final de 5 alunos, armazene em uma lista e, ao final,
salve cada nota em uma nova linha do arquivo `notas_finais_2026.txt`.
"""

# TODO: Desenvolva o algoritmo abaixo:
nota=[]
for n in range(5):
    nota_final= float(input(f"Digite a nota final do {n+1}° aluno: "))
    nota.append(nota_final)
with open("notas_finais_2026.txt","w", encoding="utf-8") as arquivo:
    for i in nota:
        arquivo.write(f"{nota}\n")
print("Notas registrada no arquivo.\n")
print("Fim do programa")