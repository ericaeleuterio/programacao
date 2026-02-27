contador = 1
soma_notas = 0
while contador <=4:
    nota = float(input(f"insira a nota do {contador} aluno"))
    if nota <0 or nota > 10:
        print("Nota inválida . a nota deve estar entre 0 e 10") 
    soma_notas  += nota
    contador +=1 
media = soma_notas/4
print("a media das 4 noats e: ," media