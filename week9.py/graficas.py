#WEEK 8, 60-75, 150, 290
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle
from matplotlib.widgets import Slider, Button, RadioButtons

from numpy import array, sin, cos, pi, zeros, linspace, arange 
from numpy import meshgrid, max, abs, arctan2  
from numpy.linalg import norm 
from random import random, uniform


def Test_plot_xy(): 
  N = 10 #numero de puntos, en lo que divido el eje x
  dt = 2*pi/N 
  t = array( [ dt*i for i in range(N+1) ] )
  print("t =", t)
  print("t[N] =", t[N], 2*pi)

  x = zeros(N+1) # it creates a vector of N+1 components equal to zero
  for i in range(0,N+1):
      x[i] = 3 * sin( t[i] )

  x = 3 * sin(t)  # eje x #equivalent to x_i = 3 sin ( t_i ) from i=0 to i=N
  y = 2 * cos(t)  # eje y

  plt.plot(t, x,  "blue") # de color azul
  plt.plot(t, x,"." ) #que se vean los puntos en las lineas de la grafica
  plt.plot(t, y,  "green") # de color verde
  plt.show() #ver el grafico

  plt.plot(y, x, "blue")
  plt.show()
Test_plot_xy()

#--------------------------------------------------------------------------------------------------
# def partition(a, b, N): 
#   x = array([a + (b-a)/N * i for i in range(0, N+1)])
#   return x

# def Test_contour(): 
#     N = 100
#     x = partition(-2*pi, 2*pi, N)
#     y = partition(-2*pi, 2*pi, N)
#     z = zeros( (len(x), len(y))  )
#     for i in range(len(x)): 
#         for j  in range(len(y)): 
#             z[i,j] = sin( x[i] ) * cos ( y[j] )

#     # Creating a filled contour plot
#     plt.contourf(z, levels = 50)

#     # Adding labels and title
#     plt.xlabel('X-axis')
#     plt.ylabel('Y-axis')
#     plt.title('Filled Contour Plot')

# # Displaying the plot
#     plt.show()
# Test_contour()