from numpy import zeros
f=open("C:/Users/hvega/OneDrive/Escritorio/PROGRAMACON PAULA/week4.py/data.csv")
content=f.read()
print(content)
lines=content.split("\n")
print(lines)
header=lines[0]
print(header)
print(lines[1])
char_numbers=lines[1].split(",")
print(char_numbers)

A=zeros((3,4))
A[0,0]=float(char_numbers[0])
for i in range(0,3):
    char_numbers=lines[i+1].split(",")
    for j in range(0,4):
        A[i,j]=float(char_numbers[j])
print(A)


