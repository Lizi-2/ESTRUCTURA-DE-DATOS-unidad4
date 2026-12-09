#divide en bloques y busca por bloques
import math
numeros = [1,3,5,7,9,15,20,30,40,56]
buscar = int(input("Ingresa el numero a buscar: "))

n = len(numeros)
salto = int(math.sqrt(n))#biblioteca de libreria define numeros enteros

inicio = 0
fin = salto
while inicio < n and numeros[min(fin,n)-1]< buscar:#min dentro del bloque le quita uno
    inicio = fin
    fin += salto
    
    if inicio >= n:
        break

for i in range(inicio,min(fin,n)):
    if numeros[i]== buscar:
        print("Numero encontrado en la posicion: ",i)
        break
else:
    print("Numero no encontrado")

#Lizette Vázquez Cortes 
    
