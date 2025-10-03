from math import *

def rotate(A,B,C):
  return (B[0]-A[0])*(C[1]-B[1])-(B[1]-A[1])*(C[0]-B[0])

def jarvismarch(A):
  n = len(A)
  P = [i for i in range(n)]
  # start point
  for i in range(1,n):
    if A[P[i]][0]<A[P[0]][0]: 
      P[i], P[0] = P[0], P[i]  
  H = [P[0]]
  del P[0]
  P.append(H[0])
  while True:
    right = 0
    for i in range(1,len(P)):
      if rotate(A[H[-1]],A[P[right]],A[P[i]])<0:
        right = i
    if P[right]==H[0]: 
      break
    else:
      H.append(P[right])
      del P[right]
  return H  

a = 0
first = True
coord = []
n = 0
while(s := input()):
    l = s.split(", ")
    x, y = int(l[0]), int(l[1])
    coord.append((x, y))
    n += 1
index = jarvismarch(coord)

if(len(index) != n):
    print("False")
else:
    print("True")