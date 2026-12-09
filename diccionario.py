alumnos = {
    1:{"nombre":"lizette","edad": 24,"carrera":"Tics"},
    2:{"nombre":"Jose","edad": 23,"carrera":"Agronomia"},
    3:{"nombre":"Guadalupe","edad": 25,"carrera":"Ganaderia"}
}
matricula=int(input("ingresa la matricula: "))
if matricula in alumnos:
    print("Datos del estudiante")
    print("Nombre",alumnos[matricula]["nombre"])
    print("Edad",alumnos[matricula]["edad"])
    print("Carrera",alumnos[matricula]["carrera"])
else:
    print("No existe")

#Lizette Vázquez Cortes 
    
