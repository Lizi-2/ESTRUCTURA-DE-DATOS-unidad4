estudiantes= input("ingresa los nombres separados por espacio: ").split()
print("Los estudiantes son: ")
for estudiante in estudiantes:
    print(estudiante)
    
print("//////////////////////////////////////////")

alumnos= input("ingresa los nombres separados por espacio: ").split()
buscar = input("Ingresa el nombre del alumno que deseas buscar: ")

if buscar in alumnos:
    print("alumno encontrado: ",buscar)
else:
    print("alumno no encontrado")

#Lizette Vázquez Cortes 
    
