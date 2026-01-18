# Servicio que administra una colección de vehículos
class GestionVehiculos:
    def __init__(self):
        self.lista_vehiculos = []

    def agregar_vehiculo(self, vehiculo):
        self.lista_vehiculos.append(vehiculo)

    def mostrar_todos(self):
        print("\n📋 Inventario del taller:\n")
        for vehiculo in self.lista_vehiculos:
            print(f"{vehiculo.mostrar_info()} → {vehiculo.acelerar()}")
