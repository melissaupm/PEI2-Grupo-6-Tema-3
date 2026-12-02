# INTEGRACIÓN TRAPEZOIDAL (IMPONIENDO UN DIFERENCIAL DE DOMINIO EQUIDISTANTE CON my_linspace)
from numpy import array
def my_linspace(a,b,n):
    diferencial= (b-a)/n
    results = array([a+i*diferencial for i in range(n+1)])
    return results
def trapezoid_integral_mylinspace(f,a,b,n):
    dominio=my_linspace(a,b,n)
    valores=f(dominio)
    diferencial = dominio[1] - dominio[0]
    return (diferencial / 2) * (valores[0] + 2 * sum(valores[1:-1]) + valores[-1])

# IMPORTANTE: El argumento es la función ella misma, los límites de integración y el número de puntos; 
# para el ejercicio, ya se dan los límites y la distribución de puntos pues 
# se dan dos listas de datos equivalentes a las creadas en la función de DOMINIO y VALORES

# INTEGRACIÓN TRAPEZOIDAL (IMPONIENDO UN DIFERENCIAL DE DOMINIO EQUIDISTANTE CON np.linspace)
def trapezoid_integral(valores, dominio):
    diferencial = dominio[1] - dominio[0]
    return (diferencial / 2) * (valores[0] + 2 * sum(valores[1:-1]) + valores[-1])