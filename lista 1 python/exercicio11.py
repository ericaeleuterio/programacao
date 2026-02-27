dias = int(input("Digite os dias: "))

anos = dias // 365
dias = dias % 365

meses = dias // 30
dias = dias % 30

print("Anos:", anos)
print("Meses:", meses)
print("Dias:", dias)