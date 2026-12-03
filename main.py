import json,os,urllib.request
URL=os.environ["MAKEFUN_ENV_URL"]
XY=[((i%4)*2+(i//4)%2,i//4) for i in range(32)]
AT={p:i for i,p in enumerate(XY)}
STEP=[[AT.get((x+dx,y+dy),-1) for dx,dy in((-1,1),(1,1),(-1,-1),(1,-1))]for x,y in XY]
JUMP=[[STEP[STEP[i][d]][d]if STEP[i][d]>=0 else-1 for d in range(4)]for i in range(32)]
NAME=[chr(97+x)+str(y+1)for x,y in XY]
def nm(path):return"".join(NAME[i]for i in path)
def men(f):return[100+7*(r:=7-y if f else y)+(5 if 2<=x<=5 and 2<=r<=5 else 0)+(8 if r==0 else 10 if r==6 else 0)for x,y in XY]
BM,WM=men(0),[-v for v in men(1)]
KG=[165+(6 if 2<=x<=5 and 2<=y<=5 else 0) for x,y in XY]
VAL={1:BM,2:KG,-1:WM,-2:[-v for v in KG]}
def dirs(p,s):return(0,1,2,3)if abs(p)==2 else(0,1)if s>0 else(2,3)
def jumps(b,s,i,p,path,out):
    more=False
    for d in dirs(p,s):
        m,t=STEP[i][d],JUMP[i][d]
        if m>=0 and t>=0 and b[m]*s<0 and b[t]==0:
            more=True
            n=b[:];n[i]=n[m]=0
            crown=abs(p)==1 and XY[t][1]==7*(s>0)
            n[t]=2*s if crown else p
            if crown or not jumps(n,s,t,p,path+[t],out):
                out.append((path+[t],n,1))
    return more
def moves(b,s):
    caps=[]
    for i,p in enumerate(b):
        if p*s>0:jumps(b,s,i,p,[i],caps)
    if caps:return caps
    quiet=[]
    for i,p in enumerate(b):
        if p*s>0:
            for d in dirs(p,s):
                t=STEP[i][d]
                if t>=0 and b[t]==0:
                    n=b[:];n[i]=0
                    crown=abs(p)==1 and XY[t][1]==7*(s>0)
                    n[t]=2*s if crown else p
                    quiet.append(([i,t],n,0))
    return quiet
def evaluate(b,s):return s*sum(VAL[p][i]for i,p in enumerate(b)if p)
class Abort(Exception):pass
TT={};nodes=0;BUDGET=20000;INF=999999
def search(b,s,depth,alpha,beta,nc):
    global nodes
    nodes+=1
    if nodes>BUDGET:raise Abort
    if nc>=40:return 0
    legal=moves(b,s)
    if not legal:return-100000-depth
    if depth<=0 and not legal[0][2]:return evaluate(b,s)
    key=(tuple(b),s,nc if nc>24 else 0)
    hit=TT.get(key)
    if hit and hit[0]>=depth:
        if hit[2]==0:return hit[1]
        if hit[2]==1:alpha=max(alpha,hit[1])
        else:beta=min(beta,hit[1])
        if alpha>=beta:return hit[1]
    a0=alpha
    legal.sort(key=lambda m:-len(m[0]))
    best=-INF
    for _,n,cap in legal:
        v=-search(n,-s,depth-1,-beta,-alpha,0 if cap else nc+1)
        best=max(best,v);alpha=max(alpha,best)
        if alpha>=beta:break
    if len(TT)<5e5:
        TT[key]=(depth,best,0 if a0<best<beta else 1 if best>=beta else 2)
    return best
def choose(pos,names):
    global nodes,BUDGET
    f=pos.split()
    b=[{".":0,"b":1,"B":2,"w":-1,"W":-2}[c]for c in f[0]];s=1 if f[1]=="b"else-1;nc=int(f[2])
    legal=moves(b,s)
    if len(legal)==1:
        name=nm(legal[0][0])
        return name if name in names else names[0]
    legal.sort(key=lambda m:-len(m[0]))
    pc=sum(p!=0 for p in b)
    BUDGET=16000 if pc>15 else 22000 if pc>8 else 34000
    best=legal[0][0];nodes=0
    for depth in range(2,16):
        try:
            alpha=-INF;scored=[]
            for path,n,cap in legal:
                v=-search(n,-s,depth-1,-INF,-alpha,0 if cap else nc+1)
                if v>alpha and alpha>-INF:
                    v=-search(n,-s,depth-1,-INF,INF,0 if cap else nc+1)
                scored.append((v,path));alpha=max(alpha,v)
            scored.sort(key=lambda t:-t[0]);best=scored[0][1]
            order={tuple(p):k for k,(_,p)in enumerate(scored)}
            legal.sort(key=lambda m:order[tuple(m[0])])
        except Abort:
            break
    name=nm(best)
    return name if name in names else names[0]
def post(path,body):
    req=urllib.request.Request(URL+path,data=json.dumps(body).encode(),headers={"content-type":"application/json"})
    with urllib.request.urlopen(req)as r:return json.load(r)
while True:
    g=post("/game",{})
    if g["status"]=="done":break
    while g["status"]=="your_move":
        g=post("/move",{"game":g["game"],"move":choose(g["position"],g["legal_moves"])})
