# cualcular las raíces de una ecuacion de segundo grado cuyos coeficientes son a,b,c complejos
import cmath
a,b,c = 0,2,3
if a == 0: #si a es igual a cero
    print("existe una unica solucion x1=", -c/b)
else:
    x1 = (-b + cmath.sqrt(b**2 - 4*a*c)) / (2*a)
    x2 = (-b - cmath.sqrt(b**2 - 4*a*c)) / (2*a)
    print("x1=", x1, "x2=", x2)