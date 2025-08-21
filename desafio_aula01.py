
# 1) Solicita ao usuário que digite seu nome
nm_user = input("Digite seu nome: ")

# 2) Solicita ao usuário que digite o valor do seu salário
vl_salario = input("Digite seu salario: ")
# Converte a entrada para um número de ponto flutuante
vl_salario = float(vl_salario)

# 3) Solicita ao usuário que digite o valor do bônus recebido
bonus = input("Digite o percentual do bonus: ")
# Converte a entrada para um número de ponto flutuante
bonus = float(bonus)

# 4) Calcule o valor do bônus final
vl_total = (1000+(vl_salario * bonus))

print("\n")
# 5) Imprime a mensagem personalizada incluindo o nome do usuário e o valor do bonus
print("Seu nome é " + nm_user, "\n")
print("Seu bonus é = R$" + str(vl_total))

# Bônus: Quantos bugs e riscos você consegue identificar nesse programa?
"""
- float so aceita ponto e nao virgula
- posso digitar valores incompativeis com o uso (numero em variavel texto)
"""