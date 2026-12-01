import json,os,sys,urllib.request as u,urllib.error as e
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
F="abcdefgh";N=0;NB=6000;TT={};HI={}
def nb(i,d,g):
 r=i//4;f=(i&3)*2+(r&1);r+=d;f+=g
 return r*4+f//2 if 0<=r<8 and 0<=f<8 else -1
def D(p,s):return((1,-1),(1,1),(-1,-1),(-1,1))if p==s+1 else((1,-1),(1,1))if s==1 else((-1,-1),(-1,1))
def jp(b,i,p,s,o,q):
 q=q+[i];x=[]
 for d,g in D(p,s):
  j=nb(i,d,g);k=nb(j,d,g)if j>=0 else-1
  if j>=0 and k>=0 and b[j]in(o,o+1)and not b[k]:
   c=bytearray(b);c[i]=0;c[j]=0;c[k]=p
   if p==s and k//4==(7 if s==1 else 0):x.append(tuple(q+[k]))
   else:
    y=jp(bytes(c),k,p,s,o,q);x+=y if y else[tuple(q+[k])]
 return x
def gn(b,s,c=0):
 o=4-s;z=[]
 for i,p in enumerate(b):
  if p in(s,s+1):z+=jp(b,i,p,s,o,[])
 if z or c:return z
 for i,p in enumerate(b):
  if p in(s,s+1):
   for d,g in D(p,s):
    j=nb(i,d,g)
    if j>=0 and not b[j]:z.append((i,j))
 return z
def ap(b,m):
 c=bytearray(b);p=c[m[0]];c[m[0]]=0
 for a,d in zip(m,m[1:]):
  r=a//4;f=(a&3)*2+(r&1);t=d//4;h=(d&3)*2+(t&1)
  if abs(t-r)==2:c[(r+t)//2*4+((f+h)//2)//2]=0
 c[m[-1]]=p+1 if p in(1,3)and m[-1]//4==(7 if p==1 else 0)else p
 return bytes(c)
def cp(m):return len(m)>2 or abs(m[1]//4-m[0]//4)==2
def ev(b):
 t=0
 for i,p in enumerate(b):
  if p:
   r=i//4;f=(i&3)*2+(r&1);v=100 if p in(1,3)else 165
   if p in(1,3):v+=(r if p==1 else 7-r)*3+(2 if 2<=f<=5 else 0)+(2 if(p==1 and r==0)or(p==3 and r==7)else 0)
   else:v+=2 if 2<=f<=5 else 0
   t+=v if p<3 else-v
 return t
def qs(b,s,a,be,q):
 global N;N+=1
 if N>NB:raise TimeoutError
 if q>=40:return 0
 m=gn(b,s)
 if not m:return-9999
 if not any(cp(x)for x in m):return ev(b)if s==1 else-ev(b)
 m.sort(key=lambda x:-len(x));v=-99999
 for x in m:
  v=max(v,-qs(ap(b,x),4-s,-be,-a,0));a=max(a,v)
  if a>=be:break
 return v
def sr(b,s,d,a,be,pl,q):
 global N;N+=1
 if N>NB:raise TimeoutError
 if q>=40:return 0
 if d<=0:return qs(b,s,a,be,q)
 k=(b,s);t=TT.get(k)
 if t and t[0]>=d:
  if t[2]==0:return t[1]
  if t[2]==1:a=max(a,t[1])
  else:be=min(be,t[1])
  if a>=be:return t[1]
 m=gn(b,s)
 if not m:return-9999+pl
 t3=t[3]if t else 0
 m.sort(key=lambda x:(x!=t3,not cp(x),-HI.get(x,0),-len(x)))
 a0=a;v=-99999;bm=m[0]
 for x in m:
  w=-sr(ap(b,x),4-s,d-1,-be,-a,pl+1,0 if cp(x)else q+1)
  if w>v:v=w;bm=x
  if v>a:a=v
  if a>=be:HI[x]=HI.get(x,0)+d*d;break
 TT[k]=(d,v,0 if v>a0 and v<be else 1 if v>=be else 2,bm)
 if len(TT)>300000:TT.clear()
 return v
def rt(b,s,ms,d,q):
 a=-99999;v=-99999;bm=ms[0];ms.sort(key=lambda x:(not cp(x),-len(x)))
 for x in ms:
  w=-sr(ap(b,x),4-s,d-1,-99999,-a,1,0 if cp(x)else q+1)
  if w>v:v=w;bm=x
  if v>a:a=v
 return bm
def ch(b,s,ms,q):
 global NB,N
 pc=sum(1 for p in b if p);NB=12000 if pc>=18 else 20000 if pc>=12 else 30000
 if len(ms)==1:return ms[0]
 bm=ms[0];N=0
 for d in range(1,10):
  try:bm=rt(b,s,ms,d,q)
  except TimeoutError:break
 return bm
def post(p,y):
 r=u.Request(U+p,data=json.dumps(y).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(r)as z:return json.load(z)
 except e.HTTPError as x:sys.exit(f"{p} {x.code}")
M={".":0,"b":1,"B":2,"w":3,"W":4}
def sq(n):return(int(n[1])-1)*4+(ord(n[0])-97)//2
def nm(i):
 r=i//4;f=(i&3)*2+(r&1);return F[f]+str(r+1)
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  p=g["position"].split();b=bytes(M[c]for c in p[0]);s=1 if p[1]=="b"else 3
  ms=[tuple(sq(m[i:i+2])for i in range(0,len(m),2))for m in g["legal_moves"]]
  mv=ch(b,s,ms,int(p[2]))
  g=post("/move",{"game":g["game"],"move":"".join(nm(i)for i in mv)})
 print(f"game {g['game']}: {g['outcome']} by {g['reason']}",file=sys.stderr)
print("done",file=sys.stderr)
