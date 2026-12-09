archivo = open("prueba.txt","r")
datos = archivo.readlines()
print("Datos recuperados")
for dato in datos:
    print(dato.strip())
archivo.close()
#Lizette Vázquez Cortes 
    
     
