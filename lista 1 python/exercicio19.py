horas_normais = float(input("Digite o número de horas normais trabalhadas: "))
horas_extras = float(input("Digite o número de horas extras trabalhadas: "))

valor_hora_normal = 10.0
valor_hora_extra = 15.0
 
salario_bruto = (horas_normais * valor_hora_normal) + (horas_extras * valor_hora_extra)

salario_liquido = salario_bruto * 0.90  # 10% de desconto

print(f"Salário bruto: R$ {salario_bruto:.2f}")
print(f"Salário líquido: R$ {salario_liquido:.2f}")