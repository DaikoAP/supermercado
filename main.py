from variables import *
import rich
import questionary

nombre_establecimiento = input("Ingrese un nombre para el supermercado: ");print("")

datos_establecimiento = {
    "Nombre de propiedad" : nombre_establecimiento,
    "Reputación" : reputacion_establecimiento_categorias["Reputacion"][0], #10/100
    "Tamaño" : "Pequeño",
    "Nivel del supermercado" : 1
}

datos_operativos = {
    "Capital inicial" : 500000,
    "Empleados" : 0,
    "Clientes diarios" : 10
}

for d_e in datos_establecimiento:
    print(f"{d_e.capitalize():<40}{str(datos_establecimiento[d_e])}")
for d_o in datos_operativos:
    print(f"{d_o.capitalize():<40}{str(datos_operativos[d_o])}")

print("\nEmpezar partida")