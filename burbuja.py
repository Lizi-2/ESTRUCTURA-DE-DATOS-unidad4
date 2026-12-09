#metodo burbuja - bubble sort (compara dos numeros mediante ciclos)
numeros = [int(x) for x in input("ingresa los numeros separados por espacio: ").split()]
for i in range(len(numeros)):
    for j in range(len(numeros)- 1):
        if numeros[j] > numeros[j + 1]:
            aux = numeros[j]
            numeros[j]=numeros[j + 1]
            numeros[j + 1] = aux
         
            
print("lista ordenada: ",numeros)

#Lizette Vázquez Cortes 
