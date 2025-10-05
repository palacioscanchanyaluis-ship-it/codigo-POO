# Importamos librerías necesarias para hacer clases abstractas
from abc import ABC, abstractmethod

# CLASE PADRE 
class Vehiculo(ABC):
    # Constructor común a todos los vehículos
    def __init__(self, marca, modelo, velocidad_maxima):
        self.marca = marca
        self.modelo = modelo
        self.velocidad_maxima = velocidad_maxima
       
    # Método abstracto 
    @abstractmethod   
    def mover(self):  
        pass 

# CLASE HIJA
class Auto(Vehiculo):
    def __init__(self, marca, modelo, velocidad_maxima, combustible, puertas):
    # Llamamos al constructor de la clase padre
        super().__init__(marca, modelo, velocidad_maxima)
        self.combustible = combustible
        self.puertas = puertas
    
    # Implementación del método abstracto
    def mover(self):
        return f"El auto {self.marca} {self.modelo} está conduciendo a gran velocidad"

# CLASE HIJA
class Avion(Vehiculo):
    def __init__(self, marca, modelo, velocidad_maxima, aerolinea, capacidad_pasajeros):
    # Llamamos al constructor de la clase padre
        super().__init__(marca, modelo, velocidad_maxima)
        self.aerolinea = aerolinea
        self.capacidad_pasajeros = capacidad_pasajeros
        
    # Implementación del método abstracto
    def mover(self):
        return f"El avión {self.marca} {self.modelo} de {self.aerolinea} está volando en los cielos"

# Creación de objetos
auto1 = Auto("Toyota", "Corolla", 220, "Gasolina", 4)
avion1 = Avion("Boeing", "737 MAX", 850, "LATAM", 180)

# Impresión de objetos
print(auto1)
print(avion1)


