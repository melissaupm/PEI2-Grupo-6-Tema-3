def g(x):
    return x**3-x-2   

def dg(x):
    return 3*x**2-1

import numpy as np
import matplotlib.pyplot as plt


T_atm=np.array([288.15, 275.15, 262.15, 249.15, 236.15, 223.15, 216.65, 216.65])
h_atm=np.array([0, 2000, 4000, 6000, 8000, 10000, 12000, 14000])
t_vuelo = np.linspace(0, 60, 1200)  # Muestreo a 20 Hz
v_vuelo = 800 * np.sin(np.pi * t_vuelo / 60) * np.exp(-0.02 * t_vuelo)

def v_vuelo(t):
    return 800 * np.sin(np.pi * t / 60) * np.exp(-0.02 * t)
def a(t):
    gamma = 1.4
    R = 287
    return np.sqrt(gamma*R*T(t))
def T(t):
    return np.interp(h(t), h_atm, T_atm)
def h(t):
    return 300*t

def M(t):
    return v_vuelo(t)/a(t)
def f(t):
    return M(t)-1.2

def df(t):
    h=1e-5
    return (f(t+h)-f(t-h))/(2*h) 

t = np.linspace(0, 60, 1200)

y = []

for ti in t:
    y.append(f(ti))

plt.plot(t, y)
plt.axhline(0, color='red')
plt.grid(True)
plt.xlabel('t (s)')
plt.ylabel('f(t)')
plt.show()

#METODO NEWTON
def my_Newton(f, df, x0):
    tolerance = 1e-10
    x1 = x0
    dx=1
    while abs(dx) > tolerance:
    
        dx = -(f(x1) / df(x1))
        x2 = x1 + dx
        x1 = x2
        #print(x1, dx)
    return x1
#print(my_Newton(f, df, 8.5))

#METODO SECANTE
def my_secante(f, x1, x0):
    tolerance = 1e-10
    dx=1
    while abs(dx) >= tolerance:
        dx = -(f(x0) * (x1 - x0)) / (f(x1) - f(x0))
        x2 = x0 + dx
        x0 = x1
        x1 = x2
        #print(x1, dx)
    return x1
#print(my_secante(f, 0, 10))

#METODO BISECCION
def my_bisection(f, a, b):
    tolerance = 1e-10
    x1, x2 = a,b
    n_iter = 0
    while abs(x2-x1) > tolerance or n_iter < 100:
        n_iter += 1
        xm = (x1+x2)/2
        if f(xm)*f(x1) >= 0:
            x2 = xm
        else:
            x1 = xm
        #print(xm, x2-x1)
        return xm
#print(my_bisection(f, 12, 14)) #No se que valores dar a a y b

# CEROS DE FUNCIONES POR MÉTODO DE LA BISECCIÓN --- FUNCIONA
def my_bissection(f,a,b):
        x1,x2 = a,b
        n_iter=0
        while abs(x1-x2)>= 1e-16 or n_iter<100:
            n_iter += 1
            xm=(x1+x2)/2
            if f(xm)*f(x2)>=0:
                x2=xm
            else:
                x1=xm
        return x1
#print(my_bissection(f, 1, 14)) #No se que valores dar a a y b
