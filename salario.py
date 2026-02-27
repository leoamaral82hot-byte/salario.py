salario = 60.20
horas_trabalhadas = float(input("Digite o número de horas trabalhadas: "))
salario_total = salario * horas_trabalhadas

if horas_trabalhadas >= 20:
    salario_total += salario_total * 0.30  
    print("Você tem direito a um bônus de 30% do salário total.")
    print(f"Salário total com bônus: R${salario_total:.2f}")
else:
    print(f"Sem bônus. O salário total é: R${salario_total:.2f}")
