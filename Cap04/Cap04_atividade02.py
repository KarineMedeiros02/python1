"""
  Cap04 - Atividade 02
  Tabuada

  Objetivos:
  Nesta atividade você vai montar uma Tabuada usando a estrutura de Loop do For e range.

  Comandos utilizados:
  Comandos for e range
"""
from os import system, name
system('cls') if(name == "nt") else system('clear')

print('*** Tabuada Simples ***')
n = int(input('Informe o multiplicador '))
for i in range(1, 11):
    print(f'{i}X{n}={n*i}')
