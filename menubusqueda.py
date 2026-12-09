while True:
    print("-----MENU BUSQUEDA-----")
    print("1.- MENU BUSQUEDA NUMEROS")
    print("2.- MENU BUSQUEDA LETRAS")
    print("3.- SALIR")
   
    opcion = input("SELECCIONA UNA OPCION: ")


    if opcion == "1":
        while True:
         print("-----MENU BUSQUEDA NUMEROS-----")
         print("1.- metodo secuencial(lineal)")
         print("2.- metodo binaria")
         print("3.- metodo interpolacion  ")
         print("4.-busqueda por saltos ")
         print("5.- busqueda exponencial")
         print("6.- SALIR")

         opcion = input("SELECCIONA UNA OPCION: ")


         if opcion == "1":
         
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
      

         elif opcion == "2":
             numeros1 =  [int(x) for x in input("ingresa los numeros separados por espacio: ").split()]

             buscar1 = int(input("Ingresa el numero a buscar: "))
             inicio = 0
             fin = len(numeros1) -1
             encontrado = False

             while inicio <= fin:
                 medio = (inicio+fin)// 2
    
                 if numeros1[medio] == buscar1:
                     print("Numero encontrado en la posicion: ",medio)
                     encontrado = True
                     break
                 elif buscar1 < numeros1[medio]:
                     fin = medio -1
                 else:
                     inicio = medio + 1
             if encontrado == False:
                  print("Numero no encontrado")

      
         elif opcion == "3":
             numeros2 =  [int(x) for x in input("ingresa los numeros separados por espacio: ").split()]
             buscar2 = int(input("Ingresa el numero a buscar: "))

             inicio1 = 0
             fin1 = len(numeros2)-1

             while inicio1 <= fin1 and buscar2 >=numeros2[inicio1] and buscar2 <= numeros2[fin1]:
                 pos = inicio1 + ((buscar2-numeros2[inicio1])*
                 (fin1- inicio1)//(numeros2[fin1]-numeros2[inicio1]))
    
                 if numeros2[pos] == buscar2:
                     print("Numero encontrado en la posicion: ",pos)
                     break
                 elif numeros2[pos]< buscar2:
                     inicio1 = pos +1
                 else:
                   fin1 = pos - 1
             else:
                 print("Numero no encontrado")

      
         elif opcion == "4":
             import math
             numeros3 =   [int(x) for x in input("ingresa los numeros separados por espacio: ").split()]
             buscar3 = int(input("Ingresa el numero a buscar: "))

             n = len(numeros3)
             salto = int(math.sqrt(n))

             inicio2 = 0
             fin2 = salto
             while inicio2 < n and numeros3[min(fin2,n)-1]< buscar3:
                 inicio2 = fin2
                 fin2 += salto
    
                 if inicio2 >= n:
                     break

             for i in range(inicio2,min(fin2,n)):
                 if numeros3[i]== buscar3:
                     print("Numero encontrado en la posicion: ",i)
                     break
             else:
                print("Numero no encontrado")
         elif opcion == "5":
             num=  [int(x) for x in input("ingresa los numeros separados por espacio: ").split()]
             bus = int(input("Ingresa el numero a buscar: "))

             nu= len(num)
             indice= -1

             if nu > 0 and num[0]== bus:
                 indice = 0
             else:
                 i = 1
             while i < nu and num[i] <=bus:
                 i = i * 2
                 inicio = i // 2
                 fin = min(i,nu -1)
    
             while inicio <= fin:
                 medio = (inicio + fin)//2
                 if num[medio] == bus:
                     indice = medio
                     break
                 elif num[medio]< bus:
                     inicio = medio + 1
                 else:
                     fin = medio -1
             if indice != -1:
                 print("Numero encontrado en el indice: ",indice)
             else:
                 print("Numero no encontrado")      
        
         elif opcion == "6":
             print("HAS SALIDO CORRECTAMENTE")
       
             break
         else:
             print("VALOR INCORRECTO")
        
    elif opcion == "2":
        while True:
         print("-----MENU BUSQUEDA LETRAS-----")
         print("1.- metodo secuencial(lineal)")
         print("2.- metodo binaria")
         print("3.- metodo interpolacion  ")
         print("4.-busqueda por saltos ")
         print("5.- busqueda exponencial")
         print("6.- SALIR")

         opcion = input("SELECCIONA UNA OPCION: ")


         if opcion == "1":
         
             palabras =  input("ingresa las letras o palabras separados por espacio: ").split()
             palabras.sort()
             buscarp = input("ingresa la palabra o la letra a buscar: ")
             encontradop = False


             for i in range(len(palabras)):
                 if palabras[i] == buscarp:
                     print("palabra o letra encontrado en la posicion: ",i)
                     encontradop = True
                     break
    
             if encontradop == False:
                 print("palabra o letra no encontrado")
      

         elif opcion == "2":
             letras =  input("ingresa las letras o palabras separados por espacio: ").split()
             letras.sort()

             buscal = input("Ingresa la letra o palabra a buscar: ")
             inicio = 0
             fin = len(letras) -1
             encontrado = False

             while inicio <= fin:
                 medio = (inicio+fin)// 2

                 if letras[medio] == buscal:
                     print("Palabra o letra encontrado en la posicion: ",medio)
                     encontrado = True
                     break
                 elif buscal < letras[medio]:
                     fin = medio -1
                 else:
                     inicio = medio + 1
             if encontrado == False:
                  print("Palabra o letra no encontrado")

      
         elif opcion == "3":
             palabra =  input("ingresa las letras o palabras separados por espacio: ").split()
             palabra.sort()
             busca = input("Ingresa la palabra o letra a buscar: ")

             inicio = 0
             fin = len(palabra) -1

             while inicio<= fin and busca >= palabra[inicio] and busca <= palabra [fin]:
                 var_inicio = ord(palabra[inicio][0])
                 var_fin = ord(palabra[fin][0])
                 var_buscar = ord(busca[0])
    
                 if var_fin == var_inicio:
                     pos = inicio
                 else: 
                     pos = inicio + ((var_buscar - var_inicio)*(fin-inicio)//(var_fin-var_inicio))
                 if palabra[pos] == busca:
                     print("Palabras encontradas en la posicion: ",pos)
                     break
                 elif palabra[pos]<busca:
                     inicio = pos +1
                 else:
                     fin = pos -1
             else:
                 print("palabra no encontrada")
        

      
         elif opcion == "4":
             import math
             pala =  input("ingresa las letras o palabras separados por espacio: ").split()
             pala.sort()
             buscapala = input("Ingresa la palabra o letra a buscar: ")

             p = len(pala)
             salto = int( math.sqrt(p))#biblioteca de libreria define numeros enteros

             inicio = 0
             fin = salto
             while inicio < p and pala[min(fin,p)-1]< buscapala:#min dentro del bloque le quita uno
                 inicio = fin
                 fin += salto
    
                 if inicio >= p:
                     break

             for i in range(inicio,min(fin,p)):
                 if pala[i]== buscapala:
                     print("palabra o letra encontrado en la posicion: ",i)
                     break
             else:
                print("palabra o letra no encontrado")
         elif opcion == "5":
             le =  input("ingresa las letras o palabras separados por espacio: ").split()
             le.sort()
             buscaletra = input("Ingresa el numero a buscar: ")

             l= len(le)
             indice= -1

             if l > 0 and le[0]== buscaletra:
                 indice = 0
             else:
                 i = 1
             while i < l and le[i] <=buscaletra:
                 i = i * 2
                 inicio = i // 2
                 fin = min(i,l -1)
    
             while inicio <= fin:
                 medio = (inicio + fin)//2
                 if le[medio] == buscaletra:
                     indice = medio
                     break
                 elif numero[medio]< buscaletra:
                     inicio = medio + 1
                 else:
                     fin = medio -1
             if indice != -1:
                 print("Palabra o letra encontrado en el indice: ",indice)
             else:
                 print("Palabra o letra no encontrado")      
        
         elif opcion == "6":
             print("HAS SALIDO CORRECTAMENTE")
       
             break
         else:
             print("VALOR INCORRECTO")

#Lizette Vázquez Cortes 
    

