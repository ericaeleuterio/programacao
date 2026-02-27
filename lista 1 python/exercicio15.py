valor = float(input("Digite o valor total da conta: "))

parte = valor / 3

carlos = int(parte)
andre = int(parte)

felipe = valor - (carlos + andre)

print("Carlos paga: R$", carlos)
print("André paga: R$", andre)
print("Felipe paga: R$", round(felipe, 2))