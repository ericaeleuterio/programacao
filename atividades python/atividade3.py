contador=1
soma_notas = 0
while contador <= 4:
    nota = float(input(f"Insira a nota do {contador} aluno"))
    soma_notas += nota
    contador+=1
    media = soma_notas/contador
    print("a media das 4 notas é: ",media)  