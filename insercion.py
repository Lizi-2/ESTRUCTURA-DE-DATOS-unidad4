#metodo de inserccion -insertion sort 

numeros = [int(x) for x in input("ingresa los numeros separados por espacio: ").split()]
for i in range(1,len(numeros)):
    actual = numeros[i]
    j=i -1
    while j >= 0 and numeros[j] > actual:
        numeros[j+1] = numeros[j]
        j-=1
        
    numeros[j + 1]=actual
print("lista ordenada: ",numeros)

#Lizette Vázquez Cortes 
    
