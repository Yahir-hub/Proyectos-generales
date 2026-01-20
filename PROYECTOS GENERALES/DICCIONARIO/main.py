#DICCIONARIO

#CREAR Y MOSTRAR DICCIONARIO
a=[]
print(a)
a={
    "Nombre":"Tesla",
    "Edad":70,
    "Domicilio":"AV. Paseo Central"
}
print(a)
print(a["Nombre"])

#MODIFICAR UN VALOR DEL DICCIONARIO
a["Edad"]=60
print(a)

#BORRA UN ELEMENTO DEL DICCIONARIO
del a["Edad"]
print(a)

a.pop("Nombre") #BORRA EL ELEMENTO SELECCIONADO
print(a)
a.popitem() #BORRA EL ULTIMO ELEMENTO
print(a)

#AGREGA UN ELEMENTO AL DICCIONARIO
a["Titulo"] = "Father of the science"
print(a)

a.keys() #ENTREGA LAS CLAVES
a.values() #ENTREGA LOS VALORES
a.items() #ENTREGA LA CLAVE - VALOR

#PRINT(a.keys())
for clave in a.keys():
    print(clave)

for valor in a.values():
    print(valor)

for clave, valor in a.items():
    print(clave, " - ", valor)

b=[
    {
    "Nombre":"Tesla",
    "Edad":68,
    "Domicilio":"AV. Paseo Central",
    "Numero celular": "4271292000"
},
{
    "Nombre":"Newton",
    "Edad":58,
    "Domicilio":"AV. Paseo Central",
    "Numero celular": "4271293000"
},
{
    "Nombre":"Einsten",
    "Edad":70,
    "Domicilio":"AV. Paseo Central",
    "Numero celular": ["4271294000", "4271298000"]
}
]

#AGREGA UN DICCIONARIO MAS A LA LISTA
b.append({
    "Nombre":"Nicolas",
    "Edad":55,
    "Domicilio":"AV. Paseo Central",
    "Numero celular": "4271295000"
})  
print(b)

#AGREGA UN ELEMENTO A NEWTON
b[1]["Codigo postal"] = "76800"
print(b)
#BORRAR EL ULTIMO ELEMENTO DEL ARREGLO
b.pop()
print("Borramos el ultimo elemento",b)

#MODIFICAR LA EDAD DE EINTEIN
b[0]["Edad"]=62
print("Einsten cumplio años",b)

#MOSTRAR EL SEGUNDO TELEFONO DE EINSTEN
print("Segundo tel de Einsten", b[0]["Telefonos"][1])