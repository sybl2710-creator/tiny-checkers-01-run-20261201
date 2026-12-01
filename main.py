import json,os,sys,urllib.request
sys.setrecursionlimit(2000)
E=os.environ.get("MAKEFUN_ENV_URL")
def p(u,b):
 e=E or sys.exit(0)
 for _ in range(3):
  try:
   with urllib.request.urlopen(urllib.request.Request(e+u,data=json.dumps(b).encode(),headers={"content-type":"application/json"})) as r:return json.load(r)
  except:pass
 return None
def pb(s):
 p=s.split();return list(p[0]),p[1],int(p[2]) if len(p)>2 else 0
def sf(sq):return ord(sq[0])-97,int(sq[1])-1
def fs(f,r):return chr(97+f)+str(r+1)
def xy(f,r):return -1 if(f+r)%2!=0 else r*4+f//2
def mv(p,m):
 b,t,q=pb(p);sqs=[m[i:i+2] for i in range(0,len(m),2)]
 si=xy(*sf(sqs[0]));pc=b[si];b[si]='.';ik=pc.isupper();fr=7 if t=='b' else 0;cap=False
 for i in range(1,len(sqs)):
  pf,pr=sf(sqs[i-1]);cf,cr=sf(sqs[i])
  if abs(cf-pf)==2:
   mi=xy((pf+cf)//2,(pr+cr)//2)
   if mi>=0:b[mi]='.';cap=True
  if not ik and cr==fr:
   pc=pc.upper();ik=True
   if i<len(sqs)-1:sqs=sqs[:i+1];break
  if i==len(sqs)-1:b[xy(cf,cr)]=pc
 nt='w' if t=='b' else 'b';nq=0 if cap else q+1
 return "".join(b)+f" {nt} {nq}"
def ev(p):
 b,t,_=pb(p);sc=0
 for i,c in enumerate(b):
  if c=='.':continue
  r=i//4
  if c=='b':sc+=100+r*12+(6 if 1<=i%4<=2 else 0)
  elif c=='B':sc+=320
  elif c=='w':sc-=100+(7-r)*12+(6 if 1<=i%4<=2 else 0)
  elif c=='W':sc-=320
 return sc if t=='b' else -sc
def gm(p):
 b,t,_=pb(p);cp={'b','B'} if t=='b' else {'w','W'};op={'w','W'} if t=='b' else {'b','B'};fr=7 if t=='b' else 0;caps=[];quants=[]
 for i,pc in enumerate(b):
  if pc not in cp:continue
  r,f=i//4,(i%4)*2+(i//4)%2;ik=pc.isupper()
  ds=[(-1,1),(1,1)] if t=='b' or ik else []
  if t=='w' or ik:ds+=[(-1,-1),(1,-1)]
  def rec(ci,cpc,cpth,ccps):
   cr,cf=ci//4,(ci%4)*2+(ci//4)%2;cik=cpc.isupper();cds=[(-1,1),(1,1)] if t=='b' or cik else []
   if t=='w' or cik:cds+=[(-1,-1),(1,-1)]
   aj=False
   for df,dr in cds:
    jf,jr=cf+2*df,cr+2*dr
    if 0<=jf<8 and 0<=jr<8:
     mii=xy(cf+df,cr+dr);ji=xy(jf,jr)
     if mii>=0 and ji>=0 and b[mii] in op and b[ji]=='.' and ji not in ccps:
      aj=True;mp=b[mii];b[mii]='.';npc=cpc
      if not cik and jr==fr:
       npc=cpc.upper();cpth.append(fs(jf,jr));ccps.append(mii)
       caps.append("".join(cpth));ccps.pop();cpth.pop();b[mii]=mp;continue
      cpth.append(fs(jf,jr));ccps.append(mii)
      rec(ji,npc,cpth,ccps)
      ccps.pop();cpth.pop();b[mii]=mp
   if not aj and ccps:caps.append("".join(cpth))
  rec(i,pc,[fs(f,r)],[])
  for df,dr in ds:
   nf,nr=f+df,r+dr
   ni=xy(nf,nr) if 0<=nf<8 and 0<=nr<8 else -1
   if ni>=0 and b[ni]=='.':quants.append(fs(f,r)+fs(nf,nr))
 return sorted(list(set(caps))) if caps else sorted(list(set(quants)))
class N:
 def __init__(self):self.t={};self.n=0;self.b=8000
 def qs(self,p,a,beta):
  self.n+=1;v=ev(p)
  if v>=beta:return beta
  if a<v:a=v
  ms=[m for m in gm(p) if abs(int(m[1][1])-int(m[0][1]))==2]
  for m in ms:
   if self.n>self.b:break
   sc=-self.qs(mv(p,m),-beta,-a)
   if sc>=beta:return beta
   if sc>a:a=sc
  return a
 def sch(self,p,d,a,beta):
  self.n+=1
  if self.n>self.b:return ev(p)
  k=(p,d)
  if k in self.t:return self.t[k]
  if d<=0:val=self.qs(p,a,beta);self.t[k]=val;return val
  ms=gm(p)
  if not ms:return -99999
  best=-999999
  for m in ms:
   if self.n>self.b:break
   v=-self.sch(mv(p,m),d-1,-beta,-a)
   if v>best:best=v
   if best>a:a=best
   if a>=beta:break
  self.t[k]=best;return best
 def bm(self,p,lm):
  if len(lm)==1:return lm[0]
  self.t.clear();self.n=0;bm=lm[0]
  for d in range(1,10):
   if self.n>self.b:break
   cb=None;cs=-999999
   for m in lm:
    if self.n>self.b:break
    v=-self.sch(mv(p,m),d-1,-1000000,1000000)
    if v>cs or cb is None:cs=v;cb=m
   if cb is not None and self.n<=self.b:bm=cb
  return bm
eng=N()
if __name__=="__main__":
 while True:
  g=p("/game",{})
  if not g or g["status"]=="done":break
  while g["status"]=="your_move":
   try:
    m=eng.bm(g["position"],g["legal_moves"])
    if m not in g["legal_moves"]:m=min(g["legal_moves"],key=lambda x:-len(x))
   except:
    m=min(g["legal_moves"],key=lambda x:-len(x))
   g=p("/move",{"game":g["game"],"move":m})
   if not g:break
  if not g:break
