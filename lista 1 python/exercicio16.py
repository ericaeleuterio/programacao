quantidade = int(input("Digite a quantidade de sanduíches: "))
queijo_gramas = quantidade * 2 * 50
presunto_gramas = quantidade * 50
carne_gramas = quantidade * 100
presunto_kg = presunto_gramas / 1000
carne_kg = carne_gramas / 1000

print("Queijo necessário (kg):", queijo_kg)
print("Presunto necessário (kg):", presunto_kg)
print("Carne necessária (kg):", carne_kg)