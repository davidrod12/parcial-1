# parcial-1
JUSTIFICACION EJERCICIO 1
 A)el error logico en el primer ejercicio esta en la linea donde aparece la ultima condicion ya que ya que la condicion anterior es un elif < 25: y luego tenemos un elif > 25: lo cual deja el valor 25 por fuera y esto genera que ninguna condicion se cumpla y cuando esto pasa Python automaticamente retorna none y por eso en la ultima linea aparece esto print(clasificar_temperatura(25))  # Imprime None.
B) Esto indica que es un paradigma imperativo, porque el programa usa condiciones y control de flujo paso a paso como lo son (if, elif) para determinar el resultado.

------------------------------------------------------------------------------------------------------------------------------------------

JUSTIFICACION EJERCICIO 2
A) El error se encuentra en la ultima linea ya que la manera correcta de acceder al salirio es print(f"Salario: {emp.get_salario()}") .
B) Es un paradigma orientado a objetos dentro del paradigma imperativo ya que esta usa clases, métodos y objetos para definir su comportamiento, esta violando el principio de encapsulamiento.

------------------------------------------------------------------------------------------------------------------------------------------

JUSTIFICACION EJERCICIO 3
A) El error de sintaxis se encuentra en la expresion = en lugar del operador de comparación ==.
B) El paradigma utilizado es Declarativo ya que mediante una comprensión de listas se describe directamente qué resultado.

------------------------------------------------------------------------------------------------------------------------------------------

JUSTIFICACION EJERCICIO 4
A)El error se encuentra en el constructor de la clase EstudianteDeportista, específicamente en la línea: Deportista._init_(nombre, edad, deporte) ya que le falta el self para que esta funcione correctamente.
B) Es un paradigma orientado a objetos dentro del paradigma imperativo ya que este se define en clases, atributos y métodos.