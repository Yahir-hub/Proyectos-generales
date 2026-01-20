print ("Hola con python")
#LISTAS
#DECLARACION DE LA LISTA E IMPRIMIR
a = []
print(a)

a = ["Hola", "Buenos dias", "Saludos"]
print (a)
print (a[1])

#MODIFICAR LISTAS

a[0] = "Hello"
print(a)
a.append("bon jorno") #AGREGA AL FINAL DE LA LISTA
print(a)
a.insert(1, "Hola") #AGREGA EN LA POSICION ELEGIDA
print(a)

#BORRAR UN ELEMENTO DE LA LISTA
a.pop() #ELIMINA EL ULTIMO ELEMENTO DE LA LISTA
print(a)

a.remove("Buenos dias") #BORRA EL ELEMENTO DEL PARAMETRO ELEGIDO
print(a)

a.clear() #BORRA TODOS LOS ELEMENTOS PERO NO LA LISTA
print(a)

#FUNCIONES
a=["Buenos dias", "Nice day", "Bounglorno", "Bounglorno"]
print(a)

#CONTAR UN ELEMENTO DE LA LISTA
print(a.count("Bounglorno"))

#CONTAR TODOS LOS ELEMENTOS DE LA LISTA
print(len(a))

#CONTAR EN QUE POSICION ESTA UN ELEMENTO
print(a.index("Nice day"))

#ORDENAR DATOS NUMERICOS
a = [8,9,10,2,5]
a.sort()
print(a)