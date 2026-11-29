#En un lista de numeros, devuelve el segundo numero mas grande
L=[5,7,2,5,9,8]
L.sort()
print(L[-2])

#Crea una funcion que recida dias, horas y minutos como lista, y los devuelva como segundos
def seconds(days:int, hours:float, minutes: float) -> float:
    hours=hours+days*24
    minutes=minutes+hours*60
    total_time=minutes*60
    return total_time
print(seconds(0,1,5))

#Escribe una función que muestre los numeros del 1 al 100, incluidos, sustituyendo los siguientes:
# -Multiplos de 3 por la palabara "fizz"
# -Multiplos de 5 por la palabra "buzz"
# -Multiplos de 3 y 5 a la vez por la palabra "fizzbuzz"
def fizbuz():
    for i in range (1,31):
        if i%3 == 0 and i%5 == 0:
            print("fizzbuzz")
        elif i%5 == 0:
            print("fizz")
        elif i%3 == 0:
            print("buzz")
        else:
            print(i)
fizbuz()