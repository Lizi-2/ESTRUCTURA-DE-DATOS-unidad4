numeros =  [int(x) for x in input("ingresa los numeros separados por espacio: ").split()]

buscar = int(input("Ingresa el numero a buscar: "))
inicio = 0
fin = len(numeros) -1
encontrado = False

while inicio <= fin:
    medio = (inicio+fin)// 2
    
    if numeros[medio] == buscar:
        print("Numero encontrado en la posicion: ",medio)
        encontrado = True
        break
    elif buscar < numeros[medio]:
        fin = medio -1
    else:
        inicio = medio + 1
if encontrado == False:
     print("Numero no encontrado")

#Lizette Vázquez Cortes 
    
