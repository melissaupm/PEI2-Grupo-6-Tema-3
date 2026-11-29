#CONJUNTOS
# A={1,2,3}
# B={4,5,3,}
# print(A|B) #union
# print(A&B) #interseccion
# print(A-B) #diferencia

#TUPLAS
# T=("Juan", 1, 3., "Juan")
# print(T[2])

#LISTAS
# L1=[1,2,3]
# L2=[1,0,4]
# L1[2]=5 #cambia el valor de la posicion 2 de la lista L1
# L=L1+L2
# print(L) #es la concatenacion de las listas L1 y L2

# L=[1, 2, 3, 3]
# print(L.count(3)) #cuenta cuantas veces se repite el 3
# L.remove(2) #elimina el 2 de la lista
# print(L)

#DICCIONARIOS
# D={"perro":"animal", "casa":["edificio","lugar que se habita"]}
# print(D["perro"]) #imprime el valor de la clave "perro"
# print(D["casa"][1]) #imprime el valor de la clave "casa" en la posicion 1

#VECTORES
from numpy import array, ndarray
V1=array([1,2,3])
V2=array([1,0,4])
# V=ndarray([2*V2])
# print(V) #es la suma de los vectores V1 y V2

def vector_sum(v1:ndarray, v2:ndarray)->ndarray:
    return v1+v2
# print(vector_sum(V1,V2)) #es la suma de los vectores V1 y V2