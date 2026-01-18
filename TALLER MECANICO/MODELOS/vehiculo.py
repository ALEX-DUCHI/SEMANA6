from abc import ABC, abstractmethod

# Clase abstracta base Vehiculo
# Demuestra abstracción, encapsulación y herencia

class Vehiculo(ABC):
    def __init__(self, marca: str, modelo: str, kilometraje: int):
        self.marca = marca
        self.modelo = modelo
        self.__kilometraje = kilometraje  # Atributo privado

    # Encapsulación: getter y setter
    def get_kilometraje(self):
        return self.__kilometraje

    def set_kilometraje(self, nuevo_km: int):
        if nuevo_km >= self.__kilometraje:
            self.__kilometraje = nuevo_km
        else:
            print("❌ Error: El kilometraje no puede disminuir.")

    # Métodos abstractos obligatorios
    @abstractmethod
    def acelerar(self):
        pass

    @abstractmethod
    def mostrar_info(self):
        pass

    # Método común para todas las subclases
    def detenerse(self):
        return f"🚗 El vehículo {self.marca} se ha detenido."
