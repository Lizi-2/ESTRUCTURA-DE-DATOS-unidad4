
while True:
     print("-----MENU RECUPERACION DE DATOS-----")
     print("1.- LISTA")
     print("2.- BUSQUEDA")
     print("3.- DICCIONARIO  ")
     print("4.- ARCHIVO ")
     print("5.- SALIR")

     opcion = input("SELECCIONA UNA OPCION: ")


     if opcion == "1":
         animales= input("ingresa nombres de animales separados por un espacio: ").split()
         print("Los animales son: ")
         for ani in animales:
            print(ani)
     elif opcion == "2":
         numeros= [int(x) for x in input("ingresa los numeros separados por espacio: ").split()]
         buscar = int(input("Ingresa el numero que deseas buscar: "))

         if buscar in numeros:
            print("Numero encontrado: ",buscar)
         else:
            print("Numero no encontrado")
             
      
     elif opcion == "3":
         autos = {
            1:{"marca":"Nisan","modelo": "versa","año":2022,"color":"blanco","tipo":"sedan"},
            2:{"marca":"Chevrolet","modelo": "Tracker","año":2023,"color":"Rojo","tipo":"suv"},
            3:{"marca":"Toyota","modelo": "prius","año":2021,"color":"plata","tipo":"hatchback"}
            }
         id=int(input("ingresa el id del auto "))
         if id in autos:
           print("Datos del auto")
           print("Marca",autos[id]["marca"])
           print("Modelo",autos[id]["modelo"])
           print("Año",autos[id]["año"])
           print("Color",autos[id]["color"])
           print("Tipo",autos[id]["tipo"])
                    
         else:
          print("No existe")
           
            
     elif opcion == "4":
         archivo = open("frutas.txt","r")
         datos = archivo.readlines()
         print("Datos recuperados")
         for dato in datos:
           print(dato.strip())
         archivo.close()
     elif opcion == "5":
         print("Has salido correctamente")
         break
     else:
         print("Valor no valido")

     #Lizette Vázquez Cortes 
    
