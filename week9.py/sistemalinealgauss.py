from numpy import zeros, dot, array
P=array([[1,1,1],[2,-1,1],[1,2,-1]])
z= array([1,0,4])
def my_Gauss(A,b):
    N= len(b)
    x=zeros(N)
    for i in range (0,N):
        for k in range (i+1,N):
            c=A[k,i]/A[i,i]
            A[k,:]=A[k,:]-c*A[i,:]
            b[k]=b[k]-b[i]*c
    for i in range(N-1, -1, -1):
        x[i]=(b[i]-dot(A[i,i+1:],x[i+1:]))/A[i,i]
    return x
print(my_Gauss(P,z))

