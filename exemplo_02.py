"""
# pergunta o numero
n1 = input("Digite um numero: ")
# pergunta outro numero
n2 = input("Digite outro numero: " )
#print("\n")

# Imprime a convertendo localmente para inteiro
print("Soma: ", int(n1) + int(n2), "\n")

# sem conversao
print("Concatenacao: ", n1+n2)
"""

#numero = 3 #int
#numero_decimal = 3.5 #float
#nome_do_usuario = "Guilherme" #str
#verdadeiro = True   #bool

# REFATORE O CODIGO ABAIXO
print(len(input("Digite o seu nome: ")), "\n") 

### codigo refatorado
nome = input("Digite o seu nome: ")
print(nome)
letras = len(nome)
print(letras, "letras.")
