#metodo de seleccion -selection sort (busca el menor de la lista desordenada)
numeros = [int(x) for x in input("ingresa los numeros separados por espacio: ").split()]
for i in range(len(numeros)):
    menor = i
    for j in range(i + 1,len(numeros)):
        if numeros[j]< numeros[menor]:
            menor = j
            
    aux = numeros[i]
    numeros[i]=numeros[menor]
    numeros[menor]= aux

print("lista ordenada: ",numeros)
#Lizette Vázquez Cortes 
    
