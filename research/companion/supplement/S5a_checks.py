"""Arithmetic line sums in S5-arith. Standard library, with the earlier s3_checks finite field routines."""
from itertools import product
def mul(x,y,n):
 z=0
 while x:
  if x&1:z^=y
  x>>=1; y<<=1
 return z&((1<<n)-1)
def power(x,k,n):
 p=1
 while k:
  if k&1:p=mul(x,p,n)
  k>>=1
  x=mul(x,x,n)
 return p
def norm(w,j):
 basis=[power(w,h,24)<<i for h in range(3) for i in range(8)]
 rows=[]
 for i in range(8):
  x=((1<<j)+1)<<i
  line=[0]*8
  for l,b in enumerate(basis):
   if (x>>l)&1:
    line[l%8]^=1<<(l//8)
    x^=b
  rows.append(line)
 p=1
 for i in range(8):
  z=rows[i][i]
  assert z&1
  p=mul(p,z,3)
  for m in range(i+1,8):
   d=mul(rows[m][i],power(z,3,3),3)
   for l in range(i+1,8):
    rows[m][l]^=mul(d,rows[i][l],3)
 return p
def basis(f,length):
 return {mul(power(3,x,length),power(9,y,length),length):(x,y) for x in range(8 if length>=5 else 4) for y in range(2 if length>=5 else 1)}
ba=basis(0,5)
bb=basis(0,3)
def norm_vu(j,l):
 return power(1+(1<<(j//3 if j%3==0 else j)),3 if j%3==0 else 1,l)
def traceSign(f,j,k,N):
 h=sum(((f>>l)&1)<<(k*l) for l in range(8))
 hp=sum(((f>>l)&1)<<(k*l) for l in range(1,8,2))
 return mul(hp>>(k*j),power(h,31,N),N)
def tate(n,hh,chars):
 # phases exponent mod8. generators 1+v^j, j=1 to n−1.
 y=[0]*8
 def accum(v,e,j):
  if j==n:
   s=(mul(v,hh,n)>>(n-1))&1
   y[(4*s-e)%8]+=1
   return
  accum(v,e,j+1)
  accum(mul(v,1+(1<<j),n),e+chars[j],j+1)
 accum(1,0,1)
 y=[y[l]-y[4+l] for l in range(4)]
 if n%2==0:
  z=[(a>>(n//2)) for a in y]
  assert sum(abs(a) for a in z)==1 and y==[a<<(n//2) for a in z],(n,hh,y)
  return next(i+(4 if a<0 else 0) for i,a in enumerate(z) if a)
 z=[(a>>(n//2)) for a in y]
 assert sum(abs(a) for a in z)==2 and y==[a<<(n//2) for a in z],(n,hh,y)
 # sum (z0+z2*i)/sqrt2
 if z[1]:return (1+{(1,1):1,(-1,1):3,(-1,-1):5,(1,-1):7}[(z[1],z[3])])%8
 return {(1,1):1,(-1,1):3,(-1,-1):5,(1,-1):7}[(z[0],z[2])]
def line_values(f,low=False):
 j=1 if f&2 else 3
 l=6-j
 by=ba if j==1 else bb
 ll=17-3*j-int(low)
 w=power(sum(((f>>i)&1)<<(3*i) for i in range(8)),21,16)<<8
 assert mul(power(w>>8,3,16),sum(((f>>i)&1)<<(3*i) for i in range(8)),16)==1
 cc=[0]+[bb[norm(w,m)][0] for m in range(1,ll)]
 rows=[]
 for a,b in product([1,3,5,7] if j==1 else [2,6],[0,4] if j==1 else [0]):
  def char(yy):
   x,y=by[yy]
   return (a*x+b*y)%8
  delta=(-char(f%(1<<l)))%8
  W=tate(l,traceSign(f,j,1,l),[0]+[char((1+(1<<i))%(1<<l)) for i in range(1,l)])
  C=[]
  for k in ([0,4] if low else [2,6]):
   ch=[0]+[char(norm_vu(m,l))+k*cc[m] for m in range(1,ll)]
   C.append(tate(ll,traceSign(f,j,3,ll),ch))
  rows.append((f,a,b,delta,W,(-5*delta)%8,*[(v-2*delta)%8 for v in C]))
 return rows
import s3_checks as s
def F(a,i=0):return a<<(2*i)
def P(a,b,n=40):return s.prod(a,b,n)
def pow4(a,b,n=40):return s.power(a,b,n)
def digit(a,j):return (a>>(2*j))&3
def tr(x,f):return x if f==1 else x^s.mul(x,x)
def coNorm(A,degree):
 return sum(F(s.mul(digit(A,j),digit(A,j)),j) for j in range(degree))
def compose(ser,v,n):
 S=0
 for j in reversed(range(n)):
  S=P(S,v,n)^digit(ser,j)
 return S
def detnorm(U,w):
 # to quadratic-character field w via power series triangular coordinates
 basis=[pow4(w,h,24)<<(2*i) for h in range(3) for i in range(8)]
 A=[]
 for i in range(8):
  x=(U^1)<<(2*i);row=[0]*8
  for k,p in enumerate(basis):
   z=digit(x,k)
   if z:
    z=s.mul(z,s.inv(digit(p,k),1))
    x^=P(p,z,24)
    row[k%8]^=F(z,k//8)
  A.append(row)
 return s.norm(A)
def quadnorm(U,d,f):
 # π² + v³π + d v + d²v⁴ + v⁵ + δv⁶ + v⁷
 h=F(d,1)^F(s.mul(d,d),4)^F(1,5)^F(f==1,6)^F(1,7)
 a,b=0,0
 for j in reversed(range(20)):
  a,b=P(b,h,13)^digit(U,j),a^(b<<6)
 y=pow4(a,2,13)^P(P(b,b,13),h,13)^P(a,b,13)<<6
 # multiply over cubic tame norm
 p=1
 for j in (1,2,3):
  p=P(p,compose(y,F(j,1),13),13)
 return sum(F(s.mul(digit(p,3*i),pow4(d,2*i,1)),i) for i in range(5))
def deltaLine(y,f,a,b):
 if f==2:y=P(y,coNorm(y,5),5)
 z=sum(digit(y,i)<<i for i in range(5))
 x,t=ba[z]
 return (a*x+b*t)%8
def doQ(a,b,f):
 d=1 if f==1 else 3
 v=0
 for _ in range(10):
  v=P(pow4(d,2),F(1,2)^P(F(1,1),pow4(v,3))^P(pow4(d,2),pow4(v,4))^pow4(v,5)^(pow4(v,6) if f==1 else 0)^pow4(v,7))
 w=P(pow4(v,4),s.inv(1^pow4(v,2)^pow4(v,3)^(v<<2),40))
 dv=sum(F(digit(v,i),i-1) for i in range(1,40,2))
 u=P(d,pow4(v,3))
 H=P(P(P(d,pow4(v,2)),dv)>>20,P(s.inv(1^u,30),P(s.inv(pow4(u>>12,5,26),26),1^(u if b==0 else 0))))
 n=20
 def evalN(U):return deltaLine(quadnorm(U,d,f),f,a,b)
 def evalR(U):
  y=detnorm(U,w)
  if y&12:raise ValueError(('bad linear',f,U,y))
  return 4*tr(digit(y,2),f)
 def add(U):return 4*tr(digit(P(H,U),19),f)
 output=[]
 for mode in range(2):
  V=0
  for j in range(10,n):
   T=[]
   for x in range(1,2 if f==1 else 4):
    U=1^F(x,j)
    e=(evalN(U)+mode*evalR(U))%8
    assert e in (0,4)
    T.append(e//4)
   y=next(z for z in range(1<<f) if [tr(s.mul(z,x),f) for x in range(1,2 if f==1 else 4)]==T)
   V^=F(y,n-j-1)
  U=P(V,s.inv(H,10),10)
  e=(add(U)-evalN(U)-mode*evalR(U))%8
  output.append((e,[digit(U,k) for k in range(10)],evalN(U),evalR(U)))
 return output

def run():
 import json
 U=[];D=[]
 for f in (3,9):
  L=line_values(f)
  for row,low in zip(L,line_values(f,True)):
   _,r,h,d,w,st,p,q=row
   assert low[-1]==low[-2]
   a=int(f==3);b=int(a and not h)
   j=(r*(3 if b else 1) if a else -r)%8
   assert 5*j*(a+2*b)%8==st
   assert [(-j+x*(b-1)+4*b*(1+a))%8 for x in (2,6)]==[p,q]
   U.append(row)
   if f==3:
    new=next(x for x in L if x[1]==(r+4)%8 and x[2]!=h)
    assert (new[4]-w)%2==1
    for deg in (1,2):
     x,y=doQ(r,h,deg)
     shift=(y[0]-x[0])%8
     assert shift==((-1)**deg*2*r)%8
     assert shift==3*(-2*j+4*a*(1+b if deg==1 else b))%8
     D.append([r,h,deg,x,y])
 J=[]
 for A in range(2,8):
  def mm(a,b):
   v=0
   while b:
    if b&1:v^=a
    b>>=1;a<<=1
    if a&8:a^=11
   return v
  def pw(a,k):
   z=1
   for _ in range(k%7):z=mm(z,a)
   return z
  t=lambda x:x^pw(x,2)^pw(x,4)
  if t(A):continue
  C=1^pw(A,-1);x=mm(C,pw(A,4));y=pw(A,2)
  Z=pw(x,3)^mm(x,y)
  assert t(mm(C,pw(Z,2)))==1
  J.append((A,C,x,y,Z))
 return dict(monomial=U,quadratic_sums=D,quartic_trace=J)

if __name__=='__main__':
 import json
 print(json.dumps(run()))

