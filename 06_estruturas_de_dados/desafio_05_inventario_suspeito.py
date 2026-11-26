"""
DESAFIO 05: O INVENTÁRIO SUSPEITO DO LABORATÓRIO
Disciplina: Lógica de Programação com Python

RELATÓRIO DA INVESTIGAÇÃO:
Elimine duplicatas usando conjuntos (set) e previna o erro KeyError em dicionários
usando o método .get().

SUA MISSÃO:
1. Obtenha a lista de itens únicos a partir de uma lista com duplicatas.
2. Consulte chaves no dicionário de forma segura sem quebrar o programa.
"""

# TODO: Desenvolva o algoritmo abaixo:
list_sla = ["teclado","teclado","teclado","mouse","mouse","cabo usb","monitor","mouse","monitor","placa mãe","cabo usb"]
# for n in range(5):
#     itens= str(input("Digite o nome de um item: "))
#     list_sla.append(itens)
list_sem_duplicates = set(list_sla)
print(f"A lista original (com duplicatas): {list_sla}")
print(f"A lista organizada(sem dupliatas): {list_sem_duplicates}")
dicionario_invent= dict.fromkeys(list_sem_duplicates)
for i in range(1):
    chave = str(input("Digite o nome do item para analísar seu estoque: "))
qtd_invent = dicionario_invent.get(chave,"em falta no inventário")
print(f"A quantidade de itens {chave} do inventário são/é {qtd_invent}")
print("Fim da analíse do inventário")