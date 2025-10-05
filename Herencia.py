# CLASE PADRE
# Definimos la clase Empleado que será la base para otras clases como Gerente
class Empleado:
    def __init__(self, nombre, apellido, edad, sexo, dni):
        # Atributos 
        self.nombre = nombre
        self.apellido = apellido
        self.edad = edad
        self.sexo = sexo
        self.dni = dni

# Método para mostrar los datos del empleado
    def mostrar_datos(self):
        return f"""Datos del Empleado:
        nombre:{self.nombre}
        apellido:{self.apellido}
        edad:{self.edad}
        sexo:{self.sexo}
        dni:{self.dni}
     """

# CLASE HIJA
# La clase Gerente hereda de Empleado y añade experiencia y salario
class Gerente(Empleado):
    def __init__(self, nombre, apellido, edad, sexo, dni, experiencia, salario):
        # Llamamos al constructor de la clase padre con super()
        super().__init__(nombre, apellido, edad, sexo, dni)
        # Nuevos atributos 
        self.experiencia = experiencia
        self.salario = salario

# Sobreescribimos el método para mostrar datos incluyendo los nuevos atributos
    def mostrar_datos(self):
        return f"""Datos del Gerente:
        nombre:{self.nombre}
        apellido:{self.apellido}
        edad:{self.edad}
        sexo:{self.sexo}
        dni:{self.dni}
        experiencia:{self.experiencia}
        salario:{self.salario}
    """

# Creamos un objeto de la clase Empleado
empleado1 = Empleado("Luis", "Palacios", 20, "masculino", 87654329)

# Creamos un objeto de la clase Gerente
gerente1 = Gerente("Miguel", "Canchanya", 40, "masculino", 65487632, "5 años", 3000)

# Mostramos los datos de ambos objetos
print(empleado1.mostrar_datos())
print(gerente1.mostrar_datos())



