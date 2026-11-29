#Calcular el factorial de un numero
def factorial(n:int) -> int: #f: N ->N
    f = 1
    for i in range(2,n+1):
        f = f*i
    return f
n=int(input("Ingrese un numero: "))
print("El factorial vale=",factorial(n))
