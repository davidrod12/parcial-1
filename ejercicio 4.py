class Persona:
    def __init__(self, nombre: str, edad: int):
        self.nombre = nombre
        self.edad = edad

    def presentarse(self):
        print(f"Hola, soy {self.nombre} y tengo {self.edad} años.")


class Estudiante(Persona):
    def __init__(self, nombre: str, edad: int, carrera: str):
        Persona.__init__(self, nombre, edad)
        self.carrera = carrera


class Deportista(Persona):
    def __init__(self, nombre: str, edad: int, deporte: str):
        Persona.__init__(self, nombre, edad)
        self.deporte = deporte


class EstudianteDeportista(Estudiante, Deportista):
    def __init__(self, nombre: str, edad: int, carrera: str, deporte: str):
        Estudiante.__init__(self, nombre, edad, carrera)
        Deportista.__init__(self, nombre, edad, deporte)


ed = EstudianteDeportista("Carlos", 20, "Ingeniería", "Fútbol")
ed.presentarse()


