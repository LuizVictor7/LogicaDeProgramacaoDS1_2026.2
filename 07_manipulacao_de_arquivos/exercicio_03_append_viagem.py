"""
EXERCÍCIO 03: Adição ao Final de Arquivo (Append)
Disciplina: Lógica de Programação com Python

ENUNCIADO:
Abra o arquivo `despesas_viagem.txt` no modo 'a' e anexe uma nova linha
de despesa sem apagar o histórico anterior.
"""

# TODO: Desenvolva o algoritmo abaixo:
with open('despesas_viagem.txt','a', encoding='utf-8') as arquivo:
    txt= str(input("Digite as depesas:"))
    arquivo.write(f'{txt}\n')
print("Despesa registrada. Histórico antigo salvo.")