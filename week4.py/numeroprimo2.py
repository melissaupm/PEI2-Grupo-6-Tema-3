#determinar si n es un numero primo a traves de una funcion
def is_prime(n:int) -> bool:
    for i in range(2,n): #[2, n-1)
        if n%i == 0:
           return False
    return True and n>1
# print( is_prime) 