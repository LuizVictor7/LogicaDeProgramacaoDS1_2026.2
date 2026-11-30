"""
EXERCÍCIO 01: Gerenciador de Contexto e Log de Rede
Disciplina: Lógica de Programação com Python

ENUNCIADO:
Use `with open("acessos_laboratorio.txt", "w")` para criar e salvar
os horários de entrada e saída de 3 turmas no laboratório.
"""

# TODO: Desenvolva o algoritmo abaixo:
with open("acessos_laboratorio.txt", "w", encoding="utf-8") as arquivo:
    for n in range(3):
        txt= str(input(f"Digite os horarios de entrada e saída da {n+1}° turma(Ex: xx:xx, yy:yy): "))
        arquivo.write(f"{txt}\n")
        print("Horário registrado com sucesso.")
print("fim do programa.")