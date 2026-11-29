import numpy as np
import matplotlib.pyplot as plt
x = voltaje_sensor = np.array([0.0, 1.25, 2.45, 3.80, 5.10])
y = fuerza_real = np.array([0.0, 15.2, 31.0, 48.5, 65.3])

m_c = np.polyfit(x, y, 1) #Ajuste lineal de los datos experimentales, de grado del polinomio 1 (recta), coeficientes = np.array([m_c])
#print(m_c) #Imprimir los coeficientes de la recta
xn = np.linspace(0, 5.5, 10) #Generar 100 puntos entre 0 y 5.5 para la recta de ajuste
yn = np.polyval(m_c, xn) #Evaluar la recta de ajuste en los puntos generados
plt.scatter(x, y, color = "red", label='Datos experimentales') #Hacer una grafica de puntos con los datos experimentales
plt.xlabel('Voltaje [V]') #Llamar al eje x "Voltaje [V]"
plt.ylabel('Fuerza [kN]') #Llamar al eje y "Fuerza [kN]"
plt.title('Calibración del sensor de empuje') #Poner un título al gráfico
plt.plot(xn, yn, color = "blue", label='Ajuste lineal') #Hacer una grafica de la recta de ajuste
plt.legend() #Enseñar la leyenda
plt.grid() #Activar la cuadrícula
#plt.show() #Mostrar el gráfico

# Funcion para regresion lineal, devuelve la ecuacion de la recta de ajuste---------------------------------------------------------------

from sistemalineal import my_Gauss
from numpy import array, transpose, matmul
def my_linear_regression(a,b):
    A_transposed = array([a**n for n in range(2)])
    A = transpose(A_transposed)
    matriz_tranformada = matmul(A_transposed, A)
    vector_tranformado = matmul(A_transposed, b)
    resultados = my_Gauss(matriz_tranformada, vector_tranformado)
    ecuacion = f"F= {resultados[1]}*V +{resultados[0]}"
    return ecuacion
print("La ecuación de la recta de ajuste del voltaje emitido por el sensor piezoelectrico traducido a empuje es:", my_linear_regression(voltaje_sensor, fuerza_real)) #Imprimir la ecuación de la recta de ajuste, no sale en pantalla
# falta redondear resultados, quizás a 2 decimales, salen demasiados (creo que 16)
# para formar la ecuación, se usa la f""" para crear una función y se llama a los coeficientes entre llaves

#Grafica de la regresion usando la funcion creada, para validar que la ecuacion es correcta y que los resultados son los mismos que los obtenidos con np.polyfit
xn = np.linspace(0, 5.5, 10) #Generar 100 puntos entre 0 y 5.5 para la recta de ajuste
yn = np.polyval(my_linear_regression(voltaje_sensor, fuerza_real), xn) #Necesita los reultados, no la ecuacion -------------------------------------------------------
plt.scatter(x, y, color = "red", label='Datos experimentales') #Hacer una grafica de puntos con los datos experimentales
plt.xlabel('Voltaje [V]') #Llamar al eje x "Voltaje [V]"
plt.ylabel('Fuerza [kN]') #Llamar al eje y "Fuerza [kN]"
plt.title('Calibración del sensor de empuje') #Poner un título al gráfico
plt.plot(xn, yn, color = "blue", label='Ajuste lineal') #Hacer una grafica de la recta de ajuste
plt.legend() #Enseñar la leyenda
plt.grid() #Activar la cuadrícula
plt.show() #Mostrar el gráfico