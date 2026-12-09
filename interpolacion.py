palabra = ["arbol","carlos","pedro"]
busca = input("Ingresa la palabra a buscar: ")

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

#Lizette Vázquez Cortes 
    
