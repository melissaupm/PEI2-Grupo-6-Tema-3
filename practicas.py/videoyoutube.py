#OPERADORES
print(10 + 5) #Suma
print(10 - 5) #Resta
print(10 * 5) #Multiplicación
print(10 / 5) #División
print(12 // 5) #División entera, quita la parte decimal
print(12 % 5) #Resto
print(3 ** 2) #Potencia

print("hola" * 3) #Repetición
print("hola" + "adios") #Concatenación
print("hola" + str(3)) #Hay que poner str porque sino no se podrian sumar las dos variables
print("hola" + "3") #Tambien puedo poner comillas
a=3
print("hola" + str(a)) #Aqui es necesario poner str 

#OPERADORES DE COMPARACIÓN
print(4<8) #True
print(4 == 8) #False, pregunta que si 4=8
print(4 != 8) #True, pregunta que si 4 es diferente de 8

print("hola" == "hola") #True
print("hola" == "adios") #False
print("hola" < "aro") #False, porque la h es mayor que la a en el abecedario
print(len("hola") < len("aro")) #False, porque la longitud de hola es mayor que la de aro
print("a" < "b") #True, porque la a es menor que la b en el abecedario

#OPERADORES LÓGICOS
print(4 < 8 and 4 == 8) #False, porque una de las dos condiciones es falsa
print(4 < 8 or 4 == 8) #True, porque una de las dos condiciones es verdadera
print(not 4 < 8) #False, porque la condición es verdadera y el not la niega
print((not(7!=7)and 6>5) and ("rozar"<"rotar" or not(3==5))) #True

#STRINGS
print("hola" + " " + "que" + " " + "tal") 
print(f"hola que tal") #f-string, permite poner variables dentro de un string, que haya espacios entre palabras, y que haya saltos de linea
other_string = "hola"
a,b,c,d = "que","tal","estas","?"
x,y,z,t = other_string
print(x) #h
print(f"{other_string} {a} {b} {c}{d}") #hola que tal estas?
print(other_string.upper()) #HOLA, convierte a mayusculas
print(other_string.lower()) #hola, convierte a minusculas
print(other_string.capitalize()) #Hola, convierte la primera letra a mayuscula
print(other_string.replace("h","H")) #Hola, reemplaza la h por H
print(len(other_string)) #4, devuelve la longitud del string
print(other_string.find("o")) #1, devuelve la posicion de la primera ocurrencia del caracter
print(other_string.count("o")) #1, devuelve el numero de ocurrencias del caracter
print(other_string.startswith("h")) #True, devuelve True si el string empieza con el caracter
print(other_string.upper().isupper()) #True, devuelve True si el string esta en mayusculas

#LISTAS, TUPLAS, SETS Y DICCIONARIOS
my_list = [1,2,3,4,2]
my_list.append(6) #Agrega un elemento al final de la lista
my_list.insert(0,8) #Agrega un elemento en la posicion 0
my_list.remove(3) #Elimina el primer elemento que sea igual a 3
my_list.pop(2) #Elimina el 2º elemento de la lista
print(my_list.pop(2)) #Imprime el elemento eliminado
print(my_list.count(2)) #Cuenta el numero de veces que aparece el elemento 2
my_list.reverse() #Invierte el orden de la lista
my_list.clear() #Elimina todos los elementos de la lista
print(my_list.index(2)) #Devuelve la posicion del primer elemento que sea igual a 2
print(my_list.sort()) #Ordena la lista de menor a mayor
my_list[1:6:2] #Empieza en la posicion 1, va hasta la 6 y va de 2 en 2
print(my_list.argmax) #la posicion en la que esta el elemento mas grande de la lista

my_tupla = (1,2,3,4,5)
my_tupla = list(my_tupla) #Convierte la tupla en lista
my_tupla = tuple(my_tupla) #Convierte la lista en tupla

my_set = {1,2,3,4,5}
print(my_set) #Imprime el set en el orden que quiera, porque los sets no tienen orden
print(my_set[1]) #Error, porque los sets no tienen orden
my_set.add(6) #Agrega un elemento al set
my_set.add(2) #No agrega el elemento porque ya existe
my_set1 = {1,2,7,5,4}
my_set.difference_update(my_set1) #Elimina los elementos que estan en my_set1 del set (la diferencia entre ambos)
print(my_set | my_set1) #Union
print(my_set & my_set1) #Intersección

my_dict = {"nombre":"Juan","edad":30,"ciudad":"Madrid"}
my_dict.keys() #Devuelve las claves del diccionario
my_dict.values() #Devuelve los valores del diccionario 
my_dict = list(my_dict) #Convierte el diccionario en lista, pero solo devuelve las claves

#CLASES
class Persona:
  def __init__(self,nombre,edad):
    self.identificacion = nombre
    self.edad = edad
  def saludar(self):
    print(f"hola, me llamo {self.identificacion} y tengo {self.edad} años")
perona_1 = Persona("Juan",30)
print(perona_1.identificacion) #Juan
print(perona_1.edad) #30
print( f"hola, me llamo {perona_1.identificacion} y tengo {perona_1.edad} años") #hola, me llamo Juan y tengo 30 años
print(perona_1.saludar()) #hola, me llamo Juan y tengo 30 años

#EXCEPCIONES
try: #Intenta ejecutar el código
  print(10/0) #Error, division por cero
except: #Si hay un error(se puede especificar el tipo de error), ejecuta el código dentro del except
  print("Error: No se puede dividir por cero")
else: #Si no hay error, ejecuta el código dentro del else, solo funciona si ha funcionado el try
  print("No hay error")
finally: #Siempre se ejecuta, haya error o no
    print("Fin del programa")

#LAMBDAS
suma = lambda x, y: x + y
print(suma(5, 3)) #8