""" Receber a entrada de dois valores correspondentes ao lados de um retangulo em cm e realizar o cálculo da área de um retangulo.
+ -> Soma
+ -> Subtração
* -> Multiplicação
/ -> Divisão"
"""

import os
os.system('cls')

print('Cálculo da área do retangulo')
lado_A = int(input("Informe a altura do retangulo:"))
lado_B = int(input("Informe a comprimento do retangulo:"))
#lado_A = int (lado_A)   Comentario de uma linha só colocar #
#lado_B = int (lado_B)
area = lado_A*lado_B
print("A área do retangulo com lados:", lado_A, "e", lado_B, "é", area)
