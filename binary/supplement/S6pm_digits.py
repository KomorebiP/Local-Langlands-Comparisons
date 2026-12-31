"""Verify binary grade computations of S6p-lower-matrix §3."""
from itertools import product
def characteristic_matrix(masks,n=8):
 # In characteristic two the determinant signs are invisible.
 A=[[] for i in range(n)]
 for j in range(n):
  A[j].append((j,1,0))
  for d,x in masks.items():
   if (x>>j)&1:A[j].append(((j+d)%n,0,(j+d)//n))
 P=set()
 for p in product(*A):
  if len(set(i[0] for i in p))<n:continue
  k=(sum(i[1] for i in p),sum(i[2] for i in p))
  P.symmetric_difference_update([k])
 return P
def rows():
 for a in range(2):
  yield 1,a,0,0,{-6:255,-4:3*a,-1:3}
  for b in range(2):
   yield 3,a,b,0,{-6:255,-4:3*a,-3:3,-2:b}
 for b in range(2):
  for c in range(2):
   yield 5,0,b,c,{-6:255,-5:3,-4:b,-3:c}
def mult(A,B):
 C={}
 for i,v in A.items():
  for j,w in B.items():
   C[i+j]=C.get(i+j,0)^sum(((v>>((k+j)%8))&(w>>k)&1)<<k for k in range(8))
 return {k:v for k,v in C.items() if v}
def add(A,B):
 C=A.copy()
 for k,v in B.items(): C[k]=C.get(k,0)^v
 return {k:v for k,v in C.items() if v}
def shift(A,n):
 return {k+n:v for k,v in A.items()}
def powr(A,n):
 P={0:255}
 for _ in range(n): P=mult(P,A)
 return P
def inv(A):
 # Remove the initial shift then take the geometric sum modulo shift nine.
 k=min(A)
 B=mult(A,{-k:255})
 h={}
 for i in range(9): h=add(h,powr(add(B,{0:255}),i))
 return mult({-k:255},h)

def residue(X):return X.get(0,0).bit_count()%2
def values(r,a,b,c,B):
 p=characteristic_matrix(B)
 e=[int((i,-6+(3*i+3)//4) in p) for i in range(9)]
 F=add({0:255},shift(powr(inv(B),3),-16))
 if r<5:
  G={-6:255,-4:3*a}
  X0=shift(powr(inv(G),3),-16)
  h=add(mult(F,inv(add({0:255},X0))),{0:255})
  sign=a^residue(mult(add(G,B),X0))^residue(mult(B,h))
 else:
  D=shift(powr(B,4),24)
  h=add(mult(F,inv(powr(D,2))),{0:255})
  sign=residue(mult(B,h))
 return e[1],e[2],e[4],e[5],sign

if __name__=='__main__':
 count=0
 for r,a,b,c,B in rows():
  expected=(0,a^b,0,0,a) if r<5 else (1^b,c,0,b,b*(1^c))
  observed=values(r,a,b,c,B)
  if observed!=expected:
   raise ValueError((r,a,b,c,observed,expected))
  count+=1
 print(count,'model checks passed')
