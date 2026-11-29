

L = [10, 20, 30, 40, 50, 60, 70]
sub = L[1:6:2] #Empieza en la posicion 1, va hasta la 6 y va de 2 en 2
#print(sub)

palabras = ["ala", "motor", "fuselaje",
"helice", "aleta"]
longs = [len(p) for p in palabras if p.startswith("a")]
#print(longs)

S= "ahola"
R=""
for c in S:
    R=c+R
#print(R) #aloha

S1= {1,2,3}
S2= {3,4,5,6}
S= S1 | S2 - S1 & S2 #Union menos Interseccion
#print(S)

T=(1,2)
#T[1]=4
#print(T[1]) #ERROR

L=[1]*1000
# print(len(L[33:444])) #[33,444) 

y=3
# print(y)

import matplotlib.pyplot as plt

x = [1, 2, 3, 4, 5]
y = [2, 4, 6, 8, 10]

plt.plot(x, y)
plt.title("Mi primera gráfica")
plt.xlabel("Eje X")
plt.ylabel("Eje Y")

#plt.show()

import numpy as np
import matplotlib.pyplot as plt

# Datos
R = 191.25           # J/(kg·K)
g0 = 3.72            # m/s²
P0 = 610             # Pa
T0 = 210             # K

# Altitud (m)
z = np.linspace(0, 100000, 1000)

# Vectores resultado
T = np.zeros_like(z)
P = np.zeros_like(z)
rho = np.zeros_like(z)

# Troposfera (0-40 km)
idx1 = z <= 40000

T[idx1] = 210 - 0.0025*z[idx1]

P[idx1] = 610 * ((210 - 0.0025*z[idx1])/210)**7.78

rho[idx1] = P[idx1]/(R*T[idx1])

# Valores en 40 km
T40 = 110
P40 = 610*(110/210)**7.78
rho40 = P40/(R*T40)

# Mesosfera (40-100 km)
idx2 = z > 40000

T[idx2] = 110

P[idx2] = P40*np.exp(-1.73e-4*(z[idx2]-40000))

rho[idx2] = rho40*np.exp(-1.73e-4*(z[idx2]-40000))

# Conversión a km para representar
z_km = z/1000

# Gráficas
plt.figure(figsize=(12,8))

plt.subplot(3,1,1)
plt.plot(z_km, T, 'b')
plt.grid(True)
plt.ylabel('T [K]')
plt.title('Atmósfera marciana')

plt.subplot(3,1,2)
plt.plot(z_km, P, 'r')
plt.grid(True)
plt.ylabel('P [Pa]')
plt.yscale('log')

plt.subplot(3,1,3)
plt.plot(z_km, rho, 'g')
plt.grid(True)
plt.ylabel(r'$\rho$ [kg/m³]')
plt.xlabel('Altitud [km]')
plt.yscale('log')

plt.tight_layout()
plt.show()
