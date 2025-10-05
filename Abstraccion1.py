# Importamos librerías necesarias para hacer clases abstractas
from abc import ABC, abstractmethod

# CLASE PADRE
class Electrodomesticos(ABC):
    # Constructor común a todos los electrodomésticos
    def __init__(self, marca, modelo, precio):
        self.marca = marca
        self.modelo = modelo
        self.precio = precio
       
    # Método abstracto 
    @abstractmethod   
    def funcionar(self):  
        pass 

# CLASE HIJA
class Lavadora(Electrodomesticos):
    def __init__(self, marca, modelo, precio, anio_fabricacion, color):
    # Llamamos al constructor de la clase padre
        super().__init__(marca, modelo, precio)
        self.anio_fabricacion = anio_fabricacion
        self.color = color
    
    # Implementación del método abstracto
    def funcionar(self):
        return f"La lavadora {self.marca} está lavando ropa"

# CLASE HIJA
class Refrigerador(Electrodomesticos):
    def __init__(self, marca, modelo, precio, anio_fabricacion, color):
    # Llamamos al constructor de la clase padre
        super().__init__(marca, modelo, precio)
        self.anio_fabricacion = anio_fabricacion
        self.color = color
        
    # Implementación del método abstracto
    def funcionar(self):
        return f"El refrigerador {self.marca} está enfriando alimentos "

# Creación de objetos
lavadora1 = Lavadora("LG", "Ecobuble", 2500, 2025, "gris")
refrigerador1 = Refrigerador("Samsung", "RT25FARADS8/PE", 1500, 2025, "negro")

# Impresión de objetos
print(lavadora1)
print(refrigerador1)
