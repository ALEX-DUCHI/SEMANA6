from MODELOS.auto import Auto
from SERVICIOS.gestion_vehiculos import GestionVehiculos

def main():
    gestion = GestionVehiculos()

    # Crear autos (no se puede instanciar Vehiculo directamente)
    auto1 = Auto("Mazda", "3", 50000, "Gasolina")
    auto2 = Auto("Chevrolet", "Captiva", 30000, "Eléctridad")
    auto3 = Auto("Toyota", "Corolla", 85000, "Híbrido")

    # Actualizar kilometraje con encapsulación
    auto1.set_kilometraje(52000)
    auto2.set_kilometraje(35000)
    auto3.set_kilometraje(88000)

    # Agregar al sistema
    gestion.agregar_vehiculo(auto1)
    gestion.agregar_vehiculo(auto2)
    gestion.agregar_vehiculo(auto3)

    # Mostrar resultados
    gestion.mostrar_todos()

if __name__ == "__main__":
    main()
