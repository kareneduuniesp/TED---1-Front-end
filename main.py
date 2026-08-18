listaAltura = []
listaGenero = []
count = 0
countMasc = 0
sumAltura = 0

for i in range(2):
    altura = float(input('Digite a altura (m): '))
    genero = str(input('Digite seu gênero (M | F): '))
    listaAltura.append(altura)
    listaGenero.append(genero)

    if listaGenero[i] == "F":
        count +=1

    if listaGenero[i] == "M":
        countMasc +=1
        sumAltura += altura

print()
print(f'Maior altura: {max(listaAltura)}\n')
print(f'Menor altura: {min(listaAltura)}\n')
print(f'Número de pessoas do gênero Feminino (F): {count}\n')

media = sumAltura / countMasc
print(f'Média da altura Masculina (M): {media:.2f}')
