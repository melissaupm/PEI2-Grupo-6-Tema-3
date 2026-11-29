#FUNCIONES

#FUNCION DEFINIDA A TROZOS
from numpy import pi, cos
def f(x:float) -> float:
    if x < -pi/2:
        return 1
    elif x <= pi/2:
        return cos(x)
    else:
        return -2
print(f(pi))
