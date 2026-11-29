#calcular la media de la asignatura a partir de las notas de los examenes y sus porcentajes
PE1 = 8
PE2 = 7
if PE1 >= 3 and PE2 >= 3:
    PE=(PE1*0.5)+(PE2*0.5)
    print("PE=",PE)
else:
    print("No se hace media")