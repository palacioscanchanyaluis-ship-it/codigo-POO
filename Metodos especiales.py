# Clase que representa un libro
class Libro:
# Método constructor (__init__) 
    def __init__(self, titulo, autor, genero_literario, idioma, pais_origen, año_publicacion):
        self.titulo = titulo
        self.autor = autor
        self.genero_literario = genero_literario
        self.idioma = idioma
        self.pais_origen = pais_origen
        self.año_publicacion = año_publicacion

# Método especial __str__ 
    def __str__(self):
        return f"""Clase: Libro
Atributos:
Titulo = {self.titulo}
Autor = {self.autor}
Genero_literario = {self.genero_literario}
Idioma = {self.idioma}
Pais_origen = {self.pais_origen}
Año_publicacion = {self.año_publicacion}
"""

# Método especial __repr__ 
    def __repr__(self):
        return f"""Clase: Libro
Atributos:
Titulo = {self.titulo} (String) Not Null
Autor = {self.autor} (String) Not Null
Genero_literario = {self.genero_literario} (String) Not Null
Idioma = {self.idioma} (String) Not Null
Pais_origen = {self.pais_origen} (String) Not Null
Año_publicacion = {self.año_publicacion} (Integer) Not Null
"""

# Crear un objeto de la clase Libro
libro1 = Libro("La ciudad y los perros", "Mario Vargas Llosa", "Novela", "Castellano", "Peru", 1963)

# Mostrar el objeto usando los métodos especiales
print(str(libro1))   
print(repr(libro1))  
