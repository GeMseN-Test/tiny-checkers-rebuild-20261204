import os,json,zlib,base64,urllib.request as u
r=[i//4 for i in range(32)];f=[i%4*2+(i//4&1)for i in range(32)];A=[chr(97+f[i])+str(r[i]+1)for i in range(32)]
OF=((3,4,-5,-4),(4,5,-4,-3))
def v(b,s,p,ds,a,t):
 o=[]
 for d in ds:
  x=p+OF[r[p]&1][d]
  if 0<=x<32 and abs(f[x]-f[p])==1 and b[x]*s<0:
   j=x+OF[r[x]&1][d]
   if 0<=j<32 and abs(f[j]-f[x])==1 and not b[j]:
    y=b[x];w=b[p];b[x]=0;b[p]=0;b[j]=w;n=v(b,s,j,ds,a+[j],t+[(x,y)]);b[j]=0;b[p]=w;b[x]=y;o+=n
 if not o and len(a)>1:o.append((tuple(a),tuple(t),0))
 return o
def G(b,s):
 o=[];q=[]
 for p in range(32):
  w=b[p]
  if w and w*s>0:
   ds=range(4)if abs(w)==2 else range(2)if w>0 else range(2,4);o+=v(b,s,p,ds,[p],[])
   for d in ds:
    x=p+OF[r[p]&1][d]
    if 0<=x<32 and abs(f[x]-f[p])==1 and not b[x]:q.append(((p,x),(),0))
 return o or q
def M(b,v):
 a,t,k=v;p=b[a[0]];c=abs(p)==1 and r[a[-1]]==(7 if p>0 else 0);z=2*p//abs(p)if c else p;b[a[0]]=0
 for w,g in t:b[w]=0
 b[a[-1]]=z;return(p,c)
def U(b,v,w):
 a,t,k=v;p,c=w;b[a[-1]]=0;b[a[0]]=p
 for z,g in t:b[z]=g
H=8;QC=117;NU=115;DE=1000
Z="c-keC32xOu5JcnYea3LA9D>UL`AA5Jb8#?UIr&mN?&+nfy1XlrKj#tM=^dR@xhI47;ISfm=T=(OZtJMx=oxyia^5E^OL5&MeP*0UCj}Hv`B>*}GKp1F=Ond`L2{5ypRJxA?WG^V8H$7dQ)U6KdXP@dwv|m_`ih`Sx%)Jc<+15aJtPWHoSVFAHEWQRXmPLMv(DK!1$8HYa!v^LqR$%z;(F!~zx|GB@8e2{5I@d+pY%!J8;uH{8#woP=2da*K6Nn_364MHyDeiMShlA$cMIQuv^SHEk|M??@0F=|FYN*1zL*$u7BEA+Pr$GHa<pPYMqPSpT0;{6JWEWYDQLIcr4?Vf;T~amnqf{f0J0H>tv?$H>g0<WUk31CiAJr9y3wv-i`+_~Eczf7kgS;G<ZUH(E%pIMoI`;cvsvy#_)T$)v(Y`Zziii3G}83Xplp?LOg+%!so`E;)6%sCC=18NtqW;Tmfg;i2Sit%>q^k!n&K0pz#aD8SXJhX$0E3Jf7WZR!Obz#<8@t%E%>Z0gdY@gFT7zvf3}Q}vI*vOcBv@RE7fFuQkYiK8@?<A1qA9D&Kx#+&*vvIx8@dR&a^XrQI9`Rlq&QE_esIrtsTcLV|QJLWuOwwzHA9tUmt~Wqh9%zf={{TSmXG~KX32f{{H*^<Mr#~_v`iX^FLCcB69"
KB=(3,2,0,0,1)
def F(c,p,s):
 k=KB[p+2];return k*32+s if c else 128+((k+2)%4)*32+31-s
def L():
 global W2,BA,RO;D=zlib.decompress(base64.b85decode(Z));W2=[D[128*H+l]-127 for l in range(H)];BA=sum((16384+D[128*H+H+l]-128)<<(16*l)for l in range(H));RO=[sum((D[(k*32+s)*H+l]+25)<<(16*l)for l in range(H))for k in range(4)for s in range(32)]*2
AC=[0,0];KC=[0]
def O(v,w,g):
 a,t,k=v;p,c=w;z=2*p//abs(p)if c else p
 for j in(0,1):
  d=RO[F(j==0,z,a[-1])]-RO[F(j==0,p,a[0])]
  for x,y in t:d-=RO[F(j==0,y,x)]
  AC[j]+=g*d
 KC[0]-=g*len(t)
def E(b,s):
 A=AC[(1-s)//2];B=AC[(1+s)//2];o=16384+32*KC[0];return sum(g*min(v,QC)**2*W2[l]for X,g in((A,1),(B,-1))for l in range(H)for v in[((X>>(16*l))&65535)-o]if v>0)*NU//DE
class X(Exception):pass
N=[0];J=-10**9
def D(m):return-sum(abs(g)for _,g in m[1])
def Y(b,s,a,e,p):
 N[0]+=1
 if N[0]>20000:raise X()
 v=E(b,s)
 if v>=e:return e
 if v>a:a=v
 z=G(b,s);c=[m for m in z if m[1]]
 if not c:return -100000+p if not z else a
 for m in sorted(c,key=D):
  w=M(b,m);O(m,w,1);x=-Y(b,-s,-e,-a,p+1);O(m,w,-1);U(b,m,w)
  if x>a:
   a=x
   if a>=e:return a
 return a
def S(b,s,d,a,e,p):
 N[0]+=1
 if N[0]>20000:raise X()
 if d<=0:return Y(b,s,a,e,p)
 z=G(b,s)
 if not z:return -100000+p
 z=sorted(z,key=D);B=J
 for m in z:
  w=M(b,m);O(m,w,1);x=-S(b,-s,d-1,-e,-a,p+1);O(m,w,-1);U(b,m,w)
  if x>B:B=x
  if x>a:
   a=x
   if a>=e:break
 return B
def K(b,s):
 z=G(b,s)
 if not z:return None
 AC[0]=BA;AC[1]=BA;k=0
 for i,p in enumerate(b):
  if p:k+=1;AC[0]+=RO[F(1,p,i)];AC[1]+=RO[F(0,p,i)]
 KC[0]=k;N[0]=0;m0=z[0]
 try:
  for d in range(2,12):
   a=J;B=J
   for m in sorted(z,key=D):
    w=M(b,m);O(m,w,1);x=-S(b,-s,d-1,J,-a,1);O(m,w,-1);U(b,m,w)
    if x>B:B=x;m0=m
    if x>a:a=x
 except X:pass
 return m0
W=os.environ.get('MAKEFUN_ENV_URL','')
def P(p,o):
 d=json.dumps(o).encode();z=u.Request(W+p,data=d);return json.load(u.urlopen(z))
L()
while True:
 try:g=P('/game',{})
 except:break
 if g.get('status')=='done':break
 n=g.get('game')
 while g.get('status')!='over':
  if 'position'not in g:break
  t=g['position'].split();b=[{'b':1,'B':2,'w':-1,'W':-2}.get(c,0)for c in t[0]];s=1 if t[1]=='b' else-1;m=K(b,s)
  if m is None:
   try:P('/resign',{'game':n})
   except:pass
   break
  try:g=P('/move',{'game':n,'move':''.join(A[x]for x in m[0])})
  except:
   try:P('/resign',{'game':n})
   except:pass
   break
