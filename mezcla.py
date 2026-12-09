# metodo de mezcla - mergesort
def merge_sort(lista):
    if len(lista) > 1:
        mitad = len(lista) // 2
        izquierda = lista[:mitad]
        derecha = lista [mitad:]
        merge_sort(izquierda)
        merge_sort(derecha)



        i = j = k = 0
        while i < len(izquierda) and j < len (derecha):
            if izquierda[i] < derecha[j]:
                lista[k] = izquierda[i]
                i += 1
            else:
                lista[k] = derecha[j]
                j += 1
            k += 1
        while i < len(izquierda):
            lista[k] = izquierda[i]
            i += 1
            k += 1

        while j < len(derecha):
            
            lista[k] = derecha[j]
            j += 1
            k += 1
numero = [int(x) for x in input("ingresa los numeros separados por espacio: ").split()]
merge_sort(numero)
print("Lista ordenada: ",numero)

#Lizette Vázquez Cortes 
    
                
        
