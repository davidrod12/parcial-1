class Empleado:
    def __init__(self, nombre: str, salario: float):
        self.nombre = nombre
        self.__salario = salario

    def get_salario(self):
        return self.__salario

    def aumentar_salario(self, porcentaje: float):
        self.__salario *= (1 + porcentaje)


emp = Empleado("Laura", 3000)
emp.aumentar_salario(0.10)
print(f"Salario: {emp.get_salario()}")
