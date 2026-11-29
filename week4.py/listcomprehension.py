# L=[i**2 for i in range(1,4)]
# print(L)

#Secuancia de los primos existentes entre 0 y N
from numeroprimo import is_prime
a=[i for i in range(2,9) if is_prime(i)]
print(a)