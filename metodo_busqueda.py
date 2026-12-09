#metodo secuencial(lineal)
numeros =  [int(x) for x in input("ingresa los numeros separados por espacio: ").split()]

buscar = int(input("ingresa el numero a buscar: "))
encontrado = False


for i in range(len(numeros)):
    if numeros[i] == buscar:
        print("Numero encontrado en la posicion: ",i)
        encontrado = True
        break
    
if encontrado == False:
    print("Numero no encontrado")

#Lizette Vázquez Cortes 
    
