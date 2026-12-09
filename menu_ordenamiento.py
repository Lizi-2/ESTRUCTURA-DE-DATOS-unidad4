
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
            
def quicksort(lista, inicio,fin):
    if inicio < fin:
        pivote = lista[fin]
        i= inicio -1
        
        for j in range(inicio, fin):
            if lista[j] <= pivote:
                i += 1
                lista[i],lista[j]=lista[j],lista[i]
        
        lista[i +1],lista[fin]=lista[fin],lista[i +1]
        p = i + 1
        
        quicksort(lista, inicio, p -1)
        quicksort(lista, p +1, fin)
                        

while True:
    print("-----MENU ORDENAMIENTO-----")
    print("1.- BURBUJA")
    print("2.- SELECCION")
    print("3.- INSERCION")
    print("4.- MEZCLA")
    print("5.- ORDENAMIENTO RAPIDO")
    print("6.- SALIR")

    opcion = input("SELECCIONA UNA OPCION: ")


    if opcion == "1":
       letra = input("ingresa letras o palabras separadas por espacio: ").split()
       for i in range(len(letra)):
          for j in range(len(letra)- 1):
            if letra[j] > letra[j + 1]:
             aux = letra[j]
             letra[j]=letra[j + 1]
             letra[j + 1] = aux
         
            
       print("lista ordenada: ",letra)

    elif opcion == "2":
      letras =  input("ingresa letras o palabras separadas por espacio: ").split()
      for i in range(len(letras)):
          menor = i
          for j in range(i + 1,len(letras)):
             if letras[j]< letras[menor]:
               menor = j
            
          aux = letras[i]
          letras[i]=letras[menor]
          letras[menor]= aux

      print("lista ordenada: ",letras)
     
      
    elif opcion == "3":
        palabra = input("ingresa letras o palabras separadas por espacio: ").split()
        for i in range(1,len(palabra)):
          actual = palabra[i]
          j=i -1
          while j >= 0 and palabra[j] > actual:
            palabra[j+1] = palabra[j]
            j-=1
        
          palabra[j + 1]=actual
        print("lista ordenada: ",palabra)
        
        
        
    elif opcion == "4":
        frase = input("ingresa letras o palabras separadas por espacio: ").split()
        merge_sort(frase)
        print("Lista ordenada: ",frase)
        
     
    elif opcion == "5":
        abe = input("ingresa letras o palabras separadas por espacio: ").split()
        quicksort(abe,0,len(abe)-1)
        print("lista ordenada: ",abe)
       
        
    elif opcion == "6":
        print("HAS SALIDO CORRECTAMENTE")
       
        break
    else:
        print("VALOR INCORRECTO")

#Lizette Vázquez Cortes 
    
