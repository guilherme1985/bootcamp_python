CONSTANTE_BONUS = 1000

# 1) Solicita ao usuário que digite seu nome
nm_user = str(input("Digite seu nome: "))

# 2) Solicita ao usuário que digite o valor do seu salário
# Converte a entrada para um número de ponto flutuante
vl_salario = float(input("Digite seu salario: "))

# 3) Solicita ao usuário que digite o valor do bônus recebido
# Converte a entrada para um número de ponto flutuante
bonus = float(input("Digite o percentual do bonus: "))

# 4) Calcule o valor do bônus final
vl_total = CONSTANTE_BONUS+vl_salario * bonus

print("\n")
# 5) Imprime a mensagem personalizada incluindo o nome do usuário e o valor do bonus
print("Seu nome é " + nm_user, "\n")
print("Seu bonus é = R$" + str(vl_total))

# <print(f> informar ao python que sera passado variavel junto ao texto, elas serao passadas dentro de chaves {}
print(f"O seu nome é {nm_user} possui o bonus de {vl_total}")


# Bônus: Quantos bugs e riscos você consegue identificar nesse programa?
"""
- float so aceita ponto e nao virgula
- posso digitar valores incompativeis com o uso (text em variavel numerica)
- digitar valores negativos
"""