#ITERACIONES
from itertools import count
# for i in count(2):
#    if i< 10:
#        print(i)
#    else:
#         break

from itertools import islice
import os
import sys
from numeroprimo import is_prime
def suma_first_prime(N:int)->int:
    return sum(islice(filter(is_prime, count(2)), N))
# print(suma_first_prime(3))    

sys.path.append(os.path.abspath("week2.py"))
from perfectnumber import perfect_number
def suma_first_perfect(N:int)->int:
    return sum(islice(filter(perfect_number, count(2)), N))
print(suma_first_perfect(3))    
