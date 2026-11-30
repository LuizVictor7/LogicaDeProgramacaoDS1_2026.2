"""
EXERCÍCIO 04: Contagem de Falhas em Logs
Disciplina: Lógica de Programação com Python

ENUNCIADO:
Leia um arquivo de texto e conte a frequência de palavras-chave de erro
exibindo o relatório consolidado.
"""

# TODO: Desenvolva o algoritmo abaixo:
contador=0
try:
    with open("registro_pedidos", "r", encoding="utf-8")as arquivo:
        for linha in arquivo:
            linha_maisc= linha.upper()
            if "ERROR" in linha_maisc or "FAIL" in linha_maisc:
                contador +=1
    print(f"Total de palavras-chaves de erro: {contador}")
except FileNotFoundError:
    print("Arquivo não encontrado.")