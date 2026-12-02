import numpy as np
import matplotlib.pyplot as plt

# 1. Calibracion del sensor principal de empuje (Voltaje [V] vs Fuerza [kN])
voltaje_sensor = np.array([0.0, 1.25, 2.45, 3.80, 5.10])
fuerza_real = np.array([0.0, 15.2, 31.0, 48.5, 65.3])

# 2. Reacciones en la plataforma de lanzamiento (Coordenadas apoyos y pesos)
# Matriz de geometria estatica (distancias en m) para el balance de masas
matriz_estatica = np.array([
    [1.0, 1.0, 1.0],      # Suma de fuerzas Z
    [0.0, 1.5, -1.5],     # Momentos en X
    [-2.0, 1.0, 1.0]      # Momentos en Y
])

vector_cargas = np.array([25000.0, 1500.0, -800.0])  # [N, Nm, Nm]

# 3. Datos de Atmosfera Estandar (Altitud [m], Temperatura [K], Presion [Pa])
h_atm = np.array([0, 2000, 4000, 6000, 8000, 10000, 12000, 14000])
T_atm = np.array([288.15, 275.15, 262.15, 249.15, 236.15, 223.15, 216.65, 216.65])
P_atm = np.array([101325, 79501, 61660, 47217, 35651, 26499, 19399, 14170])

# 4. Telemetria de vuelo: Tiempo [s] y Velocidad [m/s]
t_vuelo = np.linspace(0, 60, 1200)  # Muestreo a 20 Hz

# (Perfil simulado de velocidad de un cohete)
v_vuelo = 800 * np.sin(np.pi * t_vuelo / 60) * np.exp(-0.02 * t_vuelo)

#---------------------------------------------------------------------------------------
# APARTADO 1 - BALANCE DE MASAS (sistema lineal)
#print("El numero de condicion de la matriz es:", np.linalg.cond(matriz_estatica))  # Condición de la matriz, si es > 1e10, el sistema es mal condicionado y puede dar errores numéricos

from sistemalineal import my_Gauss, my_Jacobi, my_jacobi, my_jacobi_ia, my_LU
#print("La fuerza de reaccion en cada apoyo es:",(my_Gauss(matriz_estatica, vector_cargas)))
#print("La fuerza de reaccion en cada apoyo es:",(my_LU(matriz_estatica, vector_cargas)))

#print("La fuerza de reaccion en cada apoyo es:",(my_Jacobi(matriz_estatica, vector_cargas)))
#print("La fuerza de reaccion en cada apoyo es:",(my_jacobi_ia(matriz_estatica, vector_cargas)))

#print(np.linalg.solve(matriz_estatica, vector_cargas)) #Validacion de resultados

#---------------------------------------------------------------------------------------
# APARTADO 2 - CALIBRACIÓN DEL MOTOR (regresión lineal)
m_c = np.polyfit(voltaje_sensor, fuerza_real, 1) #Validacion de resultados, ajuste lineal de los datos experimentales, de grado del polinomio 1 (recta), coeficientes = np.array([m_c])
#print("Los coeficientes de la recta de ajuste: la pendiente es", m_c[0], "y el término independiente es", m_c[1])
xn = np.linspace(0, 5.5, 10) 
yn = np.polyval(m_c, xn) 
plt.scatter(voltaje_sensor, fuerza_real, color = "red", label='Datos experimentales') 
plt.xlabel('Voltaje [V]') 
plt.ylabel('Fuerza [kN]') 
plt.title('Calibración del sensor de empuje') 
plt.plot(xn, yn, color = "blue", label='Ajuste lineal') 
plt.legend() 
plt.grid() 
plt.show() 

#---------------------------------------------------------------------------------------
#APARTADO 3 - PERFIL ATMOSFERICO (Interpolacion 1D)

#----------------------------------------------------------------------------------------
#APARTADO 4 - BUSQUEDA DEL REGIMEN TRANSONICO (Sistema no lineal)
from sistemanolineal import f, df, my_Newton, my_secante, my_bisection
#print("El tiempo en el que el cohete alcanza el numero critico de Mach = 1.2 es:", my_Newton(f, df, 8.5), "s") 
#print("El tiempo en el que el cohete alcanza el numero critico de Mach = 1.2 es:", my_secante(f, 0, 10), "s")

#----------------------------------------------------------------------------------------
#APARTADO 5 - ACELEROMETRO VIRTUAL (Dervacion numerica)

#----------------------------------------------------------------------------------------
#APARTADO 6 - ALTITUD APOGEO (Integracion numerica)
