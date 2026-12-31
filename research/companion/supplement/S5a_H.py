"""Exact arithmetic for the cubic comparison of the two primitive families."""
from S5a_checks import mul,power
def divide(a,b,n):
 return mul(a,power(b,255,n),n)
def norm(v,j):
 basis=[power(v,h,56)<<i for h in range(7) for i in range(8)]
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
  p=mul(p,z,7)
  for m in range(i+1,8):
   d=divide(rows[m][i],z,7)
   for l in range(i+1,8):
    rows[m][l]^=mul(d,rows[i][l],7)
 return p
def mons(a,offset=0):
 return [i-offset for i in range(a.bit_length()) if (a>>i)&1]
def evaluate(e):
 h=1
 for _ in range(8):h=divide(1^(1<<35)^(1<<40),power(h,4,128),128)^(e<<8)
 assert (power(h,5,128)^(power(h,4,120)<<8)*e)==1^(1<<35)^(1<<40)
 v=divide(1<<8,h,56)
 g=e*(power(h,2,128)^(h<<8)^(1<<12)^(1<<14)^(1<<15))
 # g=pi^-16 *g, X=pi^-32*X A=pi^-5*A
 X=(1<<27)^e*power(h,4,128)
 A=(X^power(g,2,128)^(g<<16))>>27
 T=e*power(h,9,128)^(mul(X,g,128)<<24)^(mul(power(g,2,128),A,128)<<35)
 # Principal part of T after Artin-Schreier reduction
 reduced=set()
 for i in mons(T,72):
  if i>=0:continue
  while i%2==0:i//=2
  reduced^={i}
 assert reduced==({-9,-3} if e else set())
 assert (A&((1<<29)-1))==1+48*e
 assert (h&16383)==1+256*e
 # Use A'=pi^-6 Ap. For i>=4 no omitted terms affect a residue.
 T=((1<<63)^(1<<69))*e
 A&=63
 Ap=1+16*e
 signs={}
 for i in (10,9,8,7,4):
  den=1^(1<<i)^(A<<(2*i-5))
  num=((((A<<67)^T)<<(5+i)) if i%2 else 0)^(mul(T,Ap,80)<<(2*i))^((power(A,2,80)<<(2*i+67)) if i%2 else 0)^(mul(A,Ap,80)<<(i+67))
  signs[i]=(divide(num,den,78)>>77)&1
 assert [signs[i] for i in (10,9,8,7,4)]==[1,e,0,e,1]
 V=1^8^(16*e)
 X=divide(V,den,11)
 assert X==((1^128^256^1024) if e else (1^16^128^256^1024))
 beta=[0]*14
 for j in range(1,14):
  n=norm(v,j)
  for k in range(1,7):
   if (n>>k)&1:
    n=mul(n,1+(1<<k),7)
    if k%3==0:beta[j]-=3*(k//3)
    if k in (1,2):beta[j]-=k
  beta[j]%=4
 assert beta[1:]==[1,2,3,0,0,2,0,0,0,0,0,0,2]
 digit=0
 for j in range(1,14):
  if (V>>j)&1:
   V=mul(V,1+(1<<j),14)
   digit-=beta[j]
 assert digit%4==3-2*e
 return dict(e=e,signs=signs,beta=beta[1:],survivor=digit%4)
if __name__=='__main__':
 print([evaluate(e) for e in (0,1)])
