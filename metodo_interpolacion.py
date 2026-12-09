numeros =  [int(x) for x in input("ingresa los numeros separados por espacio: ").split()]
buscar = int(input("Ingresa el numero a buscar: "))
#busqueda por posiciones
inicio = 0
fin = len(numeros)-1

while inicio <= fin and buscar >=numeros[inicio] and buscar <= numeros[fin]:
    pos = inicio + ((buscar-numeros[inicio])*
    (fin- inicio)//(numeros[fin]-numeros[inicio]))
    
    if numeros[pos] == buscar:
        print("Numero encontrado en la posicion: ",pos)
        break
    elif numeros[pos]< buscar:
        inicio = pos +1
    else:
        fin = pos - 1
else:
    print("Numero no encontrado")

#Lizette Vázquez Cortes 
    
