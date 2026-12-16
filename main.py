from variables import *
from rich.console import Console
from rich.panel import Panel
import questionary

console = Console()
    
nombre_establecimiento = input("Ingrese un nombre para el supermercado: ");print("")

datos_establecimiento = {
    "Nombre del establecimiento" : nombre_establecimiento,
    "Reputación" : reputacion_establecimiento_categorias["Reputacion"][0], #10/100
    "Tamaño" : "Pequeño",
    "Nivel del supermercado" : 1
}

datos_operativos = {
    "Empleados" : 0,
    "Clientes diarios" : 10
}

for d_e in datos_establecimiento:
    print(f"{d_e.capitalize():<40}{str(datos_establecimiento[d_e])}")
    
for d_o in datos_operativos:
    print(f"{d_o.capitalize():<40}{str(datos_operativos[d_o])}")

def menu_principal():
    while True:

        console.clear()

        console.print(Panel(
            "[bold yellow]SIMULADOR DE SUPERMERCADO[/bold yellow]\n",
            f"Administración del establecimiento",
            expand=False
            )
        )

        opcion = questionary.select(
            "Menu principal",
            choices=[
                "Inventario",
                "Comprar mercadería",
                "Administrar precios",
                "Finanzas",
                "Clientes",
                "Estadísticas",
                "Mejorar establecimiento",
                "Publicidad",
                "Empleados",
                "Finalizar día",
                "Salir"
            ]
        ).ask()

        if opcion is None or opcion == "Salir":
            console.print("[yellow]Cerrando supermercado...[/yellow]")
            break

        if opcion == "Comprar mercadería":
            console.print("Comprando mercaderia...")

        if opcion == "Administrar precios":
            console.print("Cambio de precios...")

        if opcion == "Finanzas":
            console.print("Menu de finanzas...")

        if opcion == "Clientes":
            console.print("Clientes...")

        if opcion == "Estadísticas":
            console.print("Estadísticas...")
        
        if opcion == "Mejorar establecimiento":
            console.print("Menu para actualizar el establecimiento...")
        
        if opcion == "Publicidad":
            console.print("Menu de Publicidad...")
        
        if opcion == "Empleados":
            console.print("Empleados...")
        
        if opcion == "Finalizar día":
            console.print("Finalizar día...")

if __name__ == "__main__":
    menu_principal()