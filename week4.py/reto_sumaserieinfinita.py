#Suma los términos de una serie numerica generica
# import itertools
# from typing import callable
def a(n: int) -> float:
    return 1/n**2
# def min_number(N:float)-> float:
#     for N in itertools.count(1):
#      if N < 1e-16:
#        break
# def sum_infinite_serie(a:callable[[int],float],N:int) -> float:
#   for n in range (1,N+1):
#     return sum(itertools.filter(a(n),min_number))

# from itertools import count
# def sum_series(a:callable[[int],float],N:int)->float:
#   L= [a(n) for n in count(1)]
#   if sum(L)
#   return sum(L)
# print(sum_series(a))

# -----------------------------
from itertools import count, takewhile

# Serie genérica: define aquí tu término a_n
# Ejemplo: a_n = 1/n**2  (serie de Basel)
a_n = lambda n: 1 / n**2

# Precisión deseada (cuanto más pequeño, más términos se suman)
epsilon = 1e-16

# Generador infinito de términos de la serie
terminos = map(a_n, count(1))

# Filtrar términos mientras sean mayores que epsilon
terminos_significativos = takewhile(lambda x: x> epsilon, terminos)

# Suma "hasta infinito"
suma_infinito = sum(terminos_significativos)

# print("Suma aproximada hasta n = ∞:", suma_infinito)

#----------------------------------------
from typing import Callable
def mayor(a:float)->bool:
    if abs(a) > 1e-16:
        return True
    else: 
        return False

def suma_elementos(sucesion: callable[[int],float])->float:
    return sum( takewhile (mayor, (sucesion (i) for i in count (1))))

# def a(n:int)->float:
    # return 10**(-n)

# print (suma_elementos(a))

#-----------------------------------------
# def sum_serie(a:callable[[int],float],N:int)->float:
#     return sum(a(n) for n in range (1, N+1))
def sum_series_inf(a:callable):
    return sum(a(n) for n in range(1, Nmax(a)))
epsilon=1e-16
def Nmax(a):
    for i in range (1,100):
        n=10**1
        if abs(a(n))<epsilon:
            return n
    print("No se alacanza convergencia")
    exit()

print (sum_series_inf(a))