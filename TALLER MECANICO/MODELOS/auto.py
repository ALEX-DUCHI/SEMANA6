from MODELOS.vehiculo import Vehiculo

# Clase derivada Auto — demuestra herencia y polimorfismo
class Auto(Vehiculo):
    def __init__(self, marca: str, modelo: str, kilometraje: int, combustible: str):
        super().__init__(marca, modelo, kilometraje)
        self.combustible = combustible

    def acelerar(self):
        return f"🚘 El auto {self.marca} acelera usando {self.combustible}."

    def mostrar_info(self):
        return f"{self.marca} {self.modelo} | {self.get_kilometraje()} km | Combustible: {self.combustible}"
