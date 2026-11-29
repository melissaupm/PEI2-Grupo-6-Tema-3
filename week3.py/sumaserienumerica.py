#Suma los N primeros terminos de una serie numerica generica
def a(n:int)->float:
    return 1/n**2
def a1(n:int)->float:
    return 1/2**n

#IMPERATIVE
# S=0
# N=3
# for n in range(1,N+1):
#     S=S+a(n)
# # print(S)

# from typing import Callable
# def sum_series(a:callable[[int],float],N:int)->float:
#     S=0
#     for n in range(1,N+1):
#         S=S+a(n)
#     return S
# print(sum_series(a1,3))

#DECLARATIVE
def sum_series(a:callable[[int],float],N:int)->float:
  L= [a(n) for n in range(1, N+1)]
  return sum(L)
# print(sum_series(a1,3))