from art import *
# Farbwelt: Lapisblau, Ocker, Sandgold und Kalkweiss; Abend in Kupfer
MORGEN=[(0,(.12,.20,.46)),(.36,(.46,.44,.66)),(.55,(.96,.66,.50)),(.68,(1,.84,.56)),(1,(.96,.80,.56))]
TAG=[(0,(.07,.20,.50)),(.42,(.26,.48,.74)),(.64,(.74,.84,.84)),(.74,(.97,.90,.72)),(1,(.95,.84,.62))]
ABEND=[(0,(.10,.09,.26)),(.40,(.36,.18,.34)),(.58,(.82,.38,.26)),(.70,(1,.66,.34)),(1,(.8,.45,.3))]
SAND=(.90,.74,.47); STEIN=(.88,.71,.45); KALK=(.97,.94,.85); HAUT=(.60,.36,.22); HAAR=(.10,.07,.08); LEIN=(.97,.95,.88); HOLZ=(.50,.31,.17); LEHM=(.72,.52,.33); LAPIS=(.14,.28,.62); GOLD=(.95,.73,.25); ROT=(.78,.30,.18); SEIL=(.80,.66,.42); NIL=(.16,.42,.50); GRUEN=(.30,.50,.24); KRUG=(.70,.36,.20)
spin=lambda a,b:(lambda t:a+(b-a)*ease(t/1.6))
SCENES=[
dict(say=[("Dieser Stein wiegt zweieinhalb Tonnen.",2,"Dieser Stein wiegt 2,5 Tonnen."),("Und du musst ihn ziehen.",1)],txt=["Dieser Stein wiegt","2,5 Tonnen.","Und du musst ihn ziehen."],hl=1,min=4,sfx=['steps']),
dict(say=[("Du wachst in Gieseh auf. Es ist acht Uhr früh, um zweitausendfünfhundertsechzig vor Christus.",3,"Du wachst in Giseh auf. Es ist 8 Uhr früh um 2560 vor Christus.")],txt=["Du wachst in Gizeh auf.","Es ist 8 Uhr früh, um","2560 vor Christus."],hl=2,min=4.5,sfx=['wind']),
dict(say=[("Ihr baut das Grab für König Cheh-ops.",2,"Ihr baut das Grab für König Cheops."),("Rund zwanzig Jahre lang.",1,"Rund 20 Jahre lang.")],txt=["Ihr baut das Grab","für König Cheops.","Rund 20 Jahre lang."],hl=2,hours=lambda t:8+12*max(0,t-.3),min=5,sfx=['wind']),
dict(say=[("Dafür braucht ihr über zwei Millionen Blöcke.",2,"Dafür braucht ihr über 2 Millionen Blöcke."),("Etwa alle zwei Minuten kommt einer.",1)],txt=["Dafür braucht ihr über","2 Millionen Blöcke.","Etwa alle 2 Minuten einer."],hl=1,hours=spin(8,10),min=5,sfx=['steps']),
dict(say=[("Der helle Stein für die Hülle kommt mit dem Schiff über den Nil.",3)],txt=["Der helle Stein","für die Hülle kommt mit","dem Schiff über den Nil."],hl=2,hours=spin(10,13),min=4.2,sfx=['wind']),
dict(say=[("Sklaven seid ihr nicht.",1),("Am Abend gibt es Brot und Bier.",2)],txt=["Sklaven seid ihr nicht.","Am Abend gibt es","Brot und Bier."],hl=0,hours=spin(13,18.5),min=4.8),
dict(say=[("Am Ende strahlt die Pyramide weiß, hundertsechsundvierzig Meter hoch.",3,"Am Ende strahlt die Pyramide weiß, 146 Meter hoch.")],txt=["Am Ende strahlt","die Pyramide weiß,","146 Meter hoch."],hl=2,hours=8,min=4.6,sfx=['wind']),
dict(say=[("Über dreitausend Jahre lang baut niemand höher.",2,"Über 3000 Jahre lang baut niemand höher."),("Und sie steht noch heute.",1)],txt=["Über 3.000 Jahre lang","baut niemand höher.","Und sie steht noch heute."],hl=0,hours=8,min=5,sfx=['wind']),
]
def rect(c,x,y,w,h,col=None,a=1):
    if col: c.set_source_rgba(*col,a)
    c.rectangle(x,y,w,h); c.fill()
def kreis(c,x,y,r,col=None,a=1,sy=1):
    if col: c.set_source_rgba(*col,a)
    c.save(); c.translate(x,y); c.scale(1,sy); c.arc(0,0,r,0,2*pi); c.restore(); c.fill()
def linie(c,x0,y0,x1,y1,w,col=None):
    if col: c.set_source_rgb(*col)
    c.set_line_width(w); c.move_to(x0,y0); c.line_to(x1,y1); c.stroke()
def wolken(c,t,ys=(880,960),a=.6):
    for x,y,s in((40,ys[0],1.0),(760,ys[1],1.2)):
        for d,r in((0,20),(50,30),(110,24),(160,14)): kreis(c,x+d*s+t*8,y,r*s*1.9,(1,.98,.92),a*.6,.28)
def duene(c,y,col,amp=18,ph=0,w=300):
    c.set_source_rgb(*col); c.move_to(-60,H+60); [c.line_to(x,y+amp*sin(x/w+ph)+amp*.3*sin(x/90+ph)) for x in range(-60,W+80,14)]; c.line_to(W+80,H+60); c.fill()
def koerner(c,y0,y1,col,seed=3,n=90):
    r=random.Random(seed); [kreis(c,r.uniform(0,W),r.uniform(y0,y1),r.uniform(2,5),col,.5,.6) for _ in range(n)]
def pyr(c,x,b,w,frac=1,n=26,lit=STEIN,sh=None,glatt=False,seed=1,alt=False):
    "Pyramide ueber Eck; w=Basisbreite, frac=fertiger Anteil der Hoehe. Gibt die Oberkante zurueck"
    h=w*.60; sh=sh or mix(lit,(.34,.18,.20),.42); e=.14; r=random.Random(seed)
    if glatt:
        c.set_source_rgb(*lit); poly(c,[(x-w/2,b),(x,b-h),(x+w*e,b)]); c.set_source_rgb(*sh); poly(c,[(x+w*e,b),(x,b-h),(x+w/2,b-w*.0)])
        c.set_line_width(1.5)
        for j in range(1,n): u=j/n; c.set_source_rgba(.5,.42,.35,.16); c.move_to(x-w/2*(1-u),b-h*u); c.line_to(x+w*e*(1-u),b-h*u); c.line_to(x+w/2*(1-u),b-h*u); c.stroke()
        return b-h
    m=n*frac; dh=h/n
    for j in range(int(math.ceil(m))):
        u=j/n; v=1-u; part=min(1,m-j); o=(r.uniform(-.008,.008)*w if alt else 0); y=b-j*dh; xl,xm,xr=x-w/2*v+o,x+w*e*v,x+w/2*v-o
        if alt and j>n-2: continue
        q=r.uniform(-.05,.07); a=mix(lit,(1,.95,.8) if q>0 else (.45,.28,.15),abs(q)*2.2); d=mix(sh,(.9,.7,.5) if q>0 else (.1,.05,.1),abs(q)*1.6)
        if part<1: xr2=xl+(xr-xl)*part; 
        else: xr2=xr
        rect(c,xl,y-dh,min(xm,xr2)-xl,dh+1,a)
        if xr2>xm: rect(c,xm,y-dh,xr2-xm,dh+1,d)
        rect(c,xl,y-dh,min(xm,xr2)-xl,max(1.5,dh*.16),mix(a,(1,.97,.85),.45)); c.set_source_rgba(.25,.13,.10,.28); g=dh*1.5; k=xl+r.uniform(.3,1)*g
        while k<xr2-3: c.rectangle(k,y-dh,max(1.2,dh*.06),dh); k+=g*r.uniform(.7,1.4)
        c.fill()
    return b-m*dh
def aeg(c,x,y,s,k=0,pose='ab',ph=0,dir=1,geh=False,dark=0,tint=(.15,.06,.12),lean=0,last=None,kind=False):
    "Arbeiter: dunkles Haar, Leinenschurz. pose: ab, zieh, hoch, zeig, vor, hammer, sitz"
    D=lambda q:mix(q,tint,dark); hs=D(mix(HAUT,(.80,.54,.34),(k*37%10)/24)); S2=D(mix(hs,(0,0,0),.12)); st=D([LEIN,(.93,.86,.70),(.98,.97,.93),(.88,.80,.66)][k%4]); gu=D([ROT,LAPIS,GOLD,(.25,.50,.42)][k%4])
    c.save(); c.translate(x,y-(abs(sin(ph))*s*.025 if geh else 0)); c.scale(s*dir,s); c.set_line_cap(C.LINE_CAP_ROUND); u=sin(ph)*.17 if geh else .03
    if pose=='sitz':
        c.translate(0,.40); c.set_source_rgb(*D((.90,.76,.46))); poly(c,[(-.34,-.44),(.34,-.44),(.40,-.31),(-.40,-.31)])   # Matte, Schneidersitz
        c.set_source_rgb(*st); poly(c,[(-.12,-.62),(.12,-.62),(.24,-.47),(.18,-.40),(-.18,-.40),(-.24,-.47)])
        for q in(-1,1): linie(c,q*.235,-.455,-q*.09,-.375,.085,hs if q>0 else S2); kreis(c,q*.235,-.455,.05,hs if q>0 else S2); kreis(c,-q*.12,-.368,.045,hs if q>0 else S2,1,.75)
    else:
        bx=-.10 if lean else 0
        for q in(-1,1): linie(c,bx*.0+q*.05,-.45,bx+q*(.055+u),-.03,.085,hs if q>0 else S2); rect(c,bx+q*(.055+u)-.04,-.035,.12,.035,hs)
        if lean: c.translate(0,-.45); c.rotate(lean); c.translate(0,.45)
        c.set_source_rgb(*st); poly(c,[(-.115,-.62),(.115,-.62),(.17,-.30),(-.16,-.30)]); c.set_source_rgba(*mix(st,(.4,.3,.2),.35),1); poly(c,[(.02,-.60),(.07,-.60),(.12,-.30),(.06,-.30)])
    c.set_source_rgb(*hs); poly(c,[(-.145,-.94),(.145,-.94),(.11,-.60),(-.11,-.60)]); rect(c,-.118,-.645,.236,.04,gu)
    hd=[]
    for q in(-1,1):
        c.set_source_rgb(*(hs if q>0 else S2)); c.set_line_width(.066); c.move_to(q*.125,-.89)
        if pose=='zieh': h1=(.36+q*.05,-.74); c.line_to(.20+q*.05,-.68); c.line_to(*h1)
        elif pose=='hoch': h1=(q*.22+.03*sin(ph+q),-1.30); c.line_to(q*.23,-1.08); c.line_to(*h1)
        elif pose=='zeig' and q>0: h1=(.43,-1.06); c.line_to(.25,-.95); c.line_to(*h1)
        elif pose in('vor','sitz') and q>0: h1=(.30,-.86+.04*sin(ph)); c.line_to(.20,-.72); c.line_to(*h1)
        elif pose=='hammer':
            z=abs(sin(ph)); h1=(.26,-.92-.30*z) if q>0 else (.34,-.72); c.line_to(.22 if q>0 else .05,-.80); c.line_to(*h1)
        else: h1=(q*.18+(u*.5 if geh else 0),-.50); c.line_to(q*.20,-.69); c.line_to(*h1)
        c.stroke(); kreis(c,*h1,.036,hs); hd.append(h1)
    H0=D(HAAR); rect(c,-.03,-.99,.06,.06,hs); kreis(c,-.006,-1.085,.103,H0,1,1.08); rect(c,-.108,-1.09,.09,.13,H0); kreis(c,.018,-1.062,.077,hs,1,1.1); c.set_source_rgb(*H0); c.move_to(-.085,-1.05); c.curve_to(-.09,-1.2,.10,-1.2,.098,-1.09); c.line_to(-.03,-1.095); c.fill()
    [kreis(c,.022+q*.03,-1.06,.0095,H0) for q in(-1,1)]; c.set_source_rgb(*D((.40,.16,.12))); c.set_line_width(.009); c.arc(.022,-1.035,.022,.3,pi-.3); c.stroke()
    if pose=='hammer': a,b=hd[1]; linie(c,a,b+.03,a+.10,b-.12,.03,D(HOLZ)); kreis(c,a+.12,b-.15,.06,D((.55,.50,.46))); a,b=hd[0]; linie(c,a-.02,b,a+.12,b+.04,.022,D((.80,.48,.24)))
    if last=='krug': a,b=hd[1]; krug(c,a+.03,b+.05,.19,D)
    if last=='brot': a,b=hd[1]; brot(c,a+.03,b+.03,.17,D)
    c.restore()
    return [(x+dir*s*a,y+s*b) for a,b in hd]
def krug(c,x,b,h,D=lambda q:q):
    c.set_source_rgb(*D(KRUG)); c.move_to(x-h*.16,b-h); c.line_to(x+h*.16,b-h); c.curve_to(x+h*.14,b-h*.8,x+h*.42,b-h*.7,x+h*.30,b-h*.3); c.curve_to(x+h*.22,b,x-h*.22,b,x-h*.30,b-h*.3); c.curve_to(x-h*.42,b-h*.7,x-h*.14,b-h*.8,x-h*.16,b-h); c.fill()
    rect(c,x-h*.2,b-h*1.03,h*.4,h*.09,D(mix(KRUG,(1,.8,.6),.3))); kreis(c,x,b-h*1.04,h*.19,D((.99,.95,.82)),1,.4); c.set_source_rgba(1,.8,.6,.35); rect(c,x-h*.20,b-h*.62,h*.07,h*.34)
def brot(c,x,b,h,D=lambda q:q):
    "spitzes Brot aus der Tonform"
    c.set_source_rgb(*D((.82,.55,.26))); c.move_to(x-h*.42,b); c.curve_to(x-h*.38,b-h*.5,x-h*.14,b-h,x,b-h); c.curve_to(x+h*.14,b-h,x+h*.38,b-h*.5,x+h*.42,b); c.fill(); c.set_source_rgb(*D((.95,.76,.46))); c.set_line_width(h*.07)
    for v in(.3,.55): c.move_to(x-h*.16,b-h*v); c.line_to(x+h*.12,b-h*(v+.10)); c.stroke()
def block(c,x,y,w,h,col=STEIN,tief=.18):
    "Quader; x,y linke untere Ecke der Front"
    d=w*tief; c.set_source_rgb(*mix(col,(1,.97,.85),.45)); poly(c,[(x,y-h+1),(x+d,y-h-d*.6),(x+w+d,y-h-d*.6),(x+w,y-h+1)]); c.set_source_rgb(*mix(col,(.3,.15,.15),.38)); poly(c,[(x+w-1,y-h),(x+w+d,y-h-d*.6),(x+w+d,y-d*.6),(x+w-1,y)]); rect(c,x,y-h,w,h,col)
    r=random.Random(int(w)); [rect(c,x+w*r.uniform(.05,.8),y-h*r.uniform(.1,.9),w*r.uniform(.04,.14),h*.025,mix(col,(.4,.25,.15),.35)) for _ in range(9)]
def schlitten(c,x,y,w,h,col=STEIN):
    c.set_source_rgb(*HOLZ); c.move_to(x-w*.08,y-w*.09); c.line_to(x+w*1.08,y-w*.09); c.curve_to(x+w*1.20,y-w*.09,x+w*1.24,y-w*.18,x+w*1.28,y-w*.20); c.curve_to(x+w*1.28,y-w*.06,x+w*1.2,y,x+w*1.08,y); c.line_to(x-w*.08,y); c.fill(); rect(c,x-w*.08,y-w*.09,w*1.17,w*.025,mix(HOLZ,(1,.8,.5),.3)); block(c,x,y-w*.09,w,h,col,.14)
    c.set_source_rgb(*SEIL); [rect(c,x+w*u,y-w*.09-h,w*.03,h) for u in(.2,.74)]; return x+w*1.24,y-w*.13
def palme(c,x,b,h,t,lean=.1,seed=0,dark=0,tint=(.15,.06,.12)):
    D=lambda q:mix(q,tint,dark); n=14; P=[(x+lean*h*(k/n)**1.7,b-h*k/n) for k in range(n+1)]; w=h*.06
    for k in range(n): u=1-.4*k/n; c.set_source_rgb(*D(mix((.50,.34,.20),(0,0,0) if k%2 else (1,.9,.7),.14))); poly(c,[(P[k][0]-w*u*.6,P[k][1]+1),(P[k+1][0]-w*u*.45,P[k+1][1]),(P[k+1][0]+w*u*.45,P[k+1][1]),(P[k][0]+w*u*.6,P[k][1]+1)])
    X,Y=P[-1]
    for j,a in enumerate((-2.9,-2.45,-2.0,-1.57,-1.1,-.65,-.2,.2,2.95)):
        a+=.04*sin(t*1.4+j+seed); l=h*.42; ex,ey=X+cos(a)*l,Y+sin(a)*l*.8+l*.30; mx,my=X+cos(a)*l*.6,Y+sin(a)*l*1.1; nx,ny=-(ey-Y)/l*h*.05,(ex-X)/l*h*.05; c.set_source_rgb(*D(mix(GRUEN,(.65,.72,.30) if j%2 else (.05,.2,.12),.3))); c.move_to(X,Y); c.curve_to(mx+nx,my+ny,mx+nx,my+ny,ex,ey); c.curve_to(mx-nx,my-ny,mx-nx,my-ny,X,Y); c.fill()
    [kreis(c,X+d*h*.03,Y+h*.05,h*.028,D((.62,.28,.14)),1,1.3) for d in(-1,0,1)]
def haus(c,x,b,w,h,dark=0,tint=(.15,.06,.12),licht=False):
    D=lambda q:mix(q,tint,dark); c.set_source_rgb(*D(LEHM)); poly(c,[(x,b),(x+w*.03,b-h),(x+w*.97,b-h),(x+w,b)]); rect(c,x,b-h-h*.05,w,h*.08,D(mix(LEHM,(1,.85,.6),.35))); [rect(c,x+w*(.1+.2*k),b-h*.90,w*.04,h*.05,D(HOLZ)) for k in range(5)]
    rect(c,x+w*.56,b-h*.56,w*.22,h*.56,(1,.72,.34) if licht else D((.28,.16,.12))); rect(c,x+w*.53,b-h*.60,w*.28,h*.05,D(HOLZ)); rect(c,x+w*.18,b-h*.62,w*.14,h*.16,(1,.72,.34) if licht else D((.28,.16,.12)))
def setup(i):
    q=leer(); c=q.c
    if i==0:
        sky(c,W,H,TAG); glow(c,900,980,420,(1,.97,.75),.9); duene(c,1400,mix(SAND,(.9,.8,.7),.35)); pyr(c,560,1440,1020,.62,24,mix(STEIN,(.95,.88,.78),.22))
    if i==1:
        sky(c,W,H,MORGEN); glow(c,330,1330,480,(1,.93,.65),1); kreis(c,330,1330,66,(1,.95,.76)); duene(c,1450,SAND,10); pyr(c,690,1462,560,.60,18,mix(STEIN,(.95,.7,.5),.25))
        q.h=L(W,H,lambda c:(haus(c,300,1600,210,130,.05),haus(c,610,1620,250,150)))
        def room(c):
            rect(c,0,0,1300,H,(.50,.33,.21)); r=random.Random(4)
            for j in range(40):
                for k in range(-1,12): x=k*120+(j%2)*60; rect(c,x+3,j*50+3,113,43,mix((.60,.41,.26),(.38,.23,.14),r.uniform(0,.55)))
            rect(c,0,1700,1300,300,(.66,.48,.31)); rect(c,0,1700,1300,12,(.45,.29,.18)); c.set_operator(C.OPERATOR_CLEAR); c.rectangle(310,860,680,842); c.fill(); c.set_operator(C.OPERATOR_OVER)
            c.set_source_rgb(.84,.66,.42); poly(c,[(310,1700),(990,1700),(1150,H),(150,H)]); rect(c,262,812,776,52,HOLZ); rect(c,262,812,776,10,mix(HOLZ,(1,.8,.5),.35)); rect(c,286,862,26,840,(.40,.25,.15)); rect(c,988,862,26,840,(.40,.25,.15))
            # Matte mit Kopfstuetze, Krug und Brot
            c.set_source_rgb(.84,.72,.44); poly(c,[(150,1770),(560,1770),(500,1880),(60,1880)]); [linie(c,150+k*41,1770,60+k*44,1880,3,(.66,.52,.28)) for k in range(11)]; rect(c,180,1712,20,62,HOLZ); rect(c,150,1766,80,14,HOLZ); c.set_source_rgb(*HOLZ); c.set_line_width(18); c.arc(190,1680,40,.15*pi,.85*pi); c.stroke(); krug(c,1090,1800,170); brot(c,960,1830,80); brot(c,1020,1850,74)
        q.f=L(1300,H,room)
    if i==2: pass
    if i==3:
        sky(c,W,H,TAG); glow(c,180,960,380,(1,.97,.75),.8); duene(c,1180,mix(SAND,(1,.9,.7),.3),14); pyr(c,800,1200,420,.62,16,mix(STEIN,(.9,.85,.8),.35)); r=random.Random(8)
        for j,(y,x0) in enumerate(((1200,-20),(1330,150),(1460,330))):   # Steinbruch in Stufen
            rect(c,-20,y,x0+380 if j<2 else 720,H,mix(STEIN,(.5,.3,.2),.10+.06*j)); rect(c,-20,y,x0+380 if j<2 else 720,13,mix(STEIN,(1,.97,.85),.5)); [rect(c,-20+k*130+r.uniform(-10,10),y+13,6,118,(.52,.34,.22)) for k in range(1,int((x0+390 if j<2 else 720)/130)+1)]
        rect(c,-20,1590,W+60,400,mix(SAND,(.6,.4,.25),.10)); rect(c,-20,1590,W+60,8,mix(SAND,(1,1,.8),.4)); koerner(c,1610,H,(.6,.42,.25))
    if i==4: sky(c,W,H,TAG); glow(c,860,1000,420,(1,.97,.75),.8); duene(c,1290,mix(SAND,(1,.9,.75),.3),14,1); pyr(c,300,1308,420,.86,20,mix(STEIN,(.95,.9,.8),.3))
    if i==5:
        sky(c,W,H,ABEND); glow(c,760,1310,480,(1,.72,.36),1); kreis(c,760,1310,80,(1,.86,.58)); pyr(c,360,1430,720,.7,20,(.60,.34,.28),(.36,.18,.24)); duene(c,1420,(.56,.32,.25),8); haus(c,-60,1540,300,210,.35,licht=True); haus(c,830,1550,320,230,.35,licht=True); haus(c,560,1500,220,130,.42,licht=True); rect(c,0,1535,W,H,(.60,.38,.26)); koerner(c,1550,H,(.42,.25,.18))
    if i==6:
        sky(c,W,H,TAG); glow(c,540,1080,700,(1,1,.9),.9); duene(c,1560,SAND,10); q.a=L(W,H,lambda c:pyr(c,540,1590,1000,1,30,(.99,.98,.94),(.76,.77,.84),True))
    if i==7:
        sky(c,W,H,[(0,(.10,.34,.62)),(.45,(.42,.68,.84)),(.7,(.92,.92,.84)),(1,(.95,.85,.65))]); glow(c,200,1000,400,(1,1,.85),.8); duene(c,1510,mix(SAND,(1,.9,.7),.25),10); pyr(c,1010,1530,330,1,18,mix(STEIN,(.9,.85,.8),.3),alt=True,seed=4); pyr(c,500,1560,900,1,34,(.86,.69,.46),alt=True,seed=2)
    return q
def draw(q,i,t,p,c,F):
    if i==0:
        wolken(c,t); z=1+.06*p; c.translate(540,1500); c.scale(z,z); c.translate(-540,-1500)
        # Seitenrampe am Bau mit kleinen Trupps
        c.set_source_rgb(*mix(SAND,(.55,.35,.22),.25)); poly(c,[(-60,1470),(-60,1420),(640,1180),(700,1190),(700,1470)]); c.set_source_rgb(*mix(SAND,(1,.95,.8),.4)); poly(c,[(-60,1420),(640,1180),(700,1190),(-60,1436)])
        for k in range(3):
            u=(t*.035+k*.33)%1; x=-40+660*u; y=1418-236*u; c.save(); c.translate(x,y); c.rotate(-.33); block(c,-26,0,30,20,KALK); [aeg(c,26+17*j,4,46,j+k,'zieh',t*6+j,geh=True,lean=.25) for j in range(3)]; c.restore()
        duene(c,1480,mix(SAND,(.6,.4,.25),.12),8,2)
        # Vordergrund: Rampe, Trupp zieht
        c.save(); c.translate(540,1700); c.rotate(-.12); c.translate(-540,-1700); rect(c,-200,1700,1500,600,(.66,.45,.29)); rect(c,-200,1700,1500,16,(.95,.80,.54)); off=(t*70)%150
        for k in range(-1,10): rect(c,k*150-off-40,1716,118,20,HOLZ); rect(c,k*150-off-40,1716,118,5,mix(HOLZ,(1,.8,.5),.35))
        r=random.Random(2); [rect(c,(r.uniform(0,1500)-t*70)%1500-200,r.uniform(1760,2100),r.uniform(30,90),5,(.52,.33,.21)) for _ in range(40)]
        ru=6*sin(t*7); hx,hy=schlitten(c,110+ru*.5,1702,330,250); Y=1702
        aeg(c,20+ru*.5,Y,330,3,'vor',t*5,geh=True,lean=.3)
        for k in range(3): aeg(c,650+k*175+ru*.4,Y,(360,375,355)[k],k,'zieh',t*5+k*1.3,geh=True,lean=.34)
        linie(c,hx,hy,790,Y-232,10,SEIL); linie(c,790,Y-232,1300,Y-236,10,SEIL)
        for k in range(5): u=(t*.9+k/5)%1; kreis(c,10-90*u,1696-40*u-10*k%3,14+30*u,(.95,.84,.62),.4*(1-u))
        c.restore()
    elif i==1:
        birds(c,t,6,1060,(.25,.16,.30),45)
        put(c,q.h); [aeg(c,(330+k*110+t*26)%700+230,1680,(150,160,145,155)[k],k,'ab',t*6+k,geh=True) for k in range(4)]
        z=1+.10*p*p; c.translate(540,1350); c.scale(z,z); c.translate(-650,-1350); put(c,q.f)
    elif i==2:
        # Zeitraffer: Tag und Nacht wechseln, die Pyramide waechst
        n=.5-.5*cos(t*pi*1.25); sky(c,W,H,[(0,mix((.08,.22,.52),(.03,.04,.14),n)),(.45,mix((.36,.54,.76),(.07,.09,.26),n)),(.74,mix((.98,.88,.66),(.20,.18,.36),n)),(1,mix(SAND,(.2,.16,.3),n))])
        r=random.Random(7); [kreis(c,r.uniform(0,W),r.uniform(760,1400),r.uniform(1.5,3.5),CREAM,n*r.uniform(.4,1)) for _ in range(70)]
        for k,co in((0,(1,.93,.66)),(1,(.93,.94,1))):
            a=t*pi*1.25+pi/2+k*pi; X=540-560*cos(a); Y=1430-470*sin(a)
            if Y<1480: glow(c,X,Y,190,co,.6); kreis(c,X,Y,50,co)
        g=mix(SAND,(.16,.13,.28),n*.65); duene(c,1480,mix(g,(1,1,.9),.08),10); e=min(1,t/4.3); e=.10+.84*(e*e*(3-2*e)); li=mix(STEIN,(.28,.24,.44),n*.62); top=pyr(c,560,1560,920,e,26,li)
        # Rampe waechst mit
        hh=1560-top; rx=560-460*(1-e); dd=mix(mix(SAND,(.5,.3,.2),.28),(.14,.11,.26),n*.6); c.set_source_rgb(*dd); poly(c,[(-80,1640),(rx+30,top+4),(rx+150,top+4),(330,1640)]); c.set_source_rgb(*mix(dd,(1,.9,.7),.25)); poly(c,[(-80,1640),(rx+30,top+4),(rx+52,top+4),(-20,1640)])
        duene(c,1605,g,8,1)
        for k in range(6): X=(k*210+t*120)%1300-120; schl=k%2; aeg(c,X,1770+30*(k%3),210+20*(k%3),k,'zieh' if schl else 'ab',t*9+k,geh=True,lean=.25*schl,dark=n*.5,tint=(.06,.05,.2)); (block(c,X-170,1772+30*(k%3),100,70,mix(STEIN,(.1,.1,.3),n*.5)),linie(c,X-66,1740+30*(k%3),X+78,1612+30*(k%3)+18,5,mix(SEIL,(.1,.1,.3),n*.5))) if schl else None
    elif i==3:
        wolken(c,t,(880,940))
        for k,(x,y,s) in enumerate(((70,1206,180),(250,1206,180),(330,1336,210),(470,1466,240),(130,1466,235))): 
            (X,Y),_=aeg(c,x,y,s,k,'hammer',t*6+k*1.1)
            if abs(sin(t*6+k*1.1))<.35: [kreis(c,X+s*.12+10*j,Y+6*j-4,4,(1,.96,.8)) for j in range(3)]
            block(c,x+s*.42,y+2,s*.36,s*.34,mix(STEIN,(1,.95,.8),.2))
        # Schlitten rollen in dichter Folge
        v=230
        for row,(y,s,o) in enumerate(((1680,230,0),(1860,290,310))):
            for k in range(3):
                X=(o+k*620+t*v*(1 if row==0 else 1.15))%1860-560; w=s*.62; hx,hy=schlitten(c,X,y,w,w*.72,(STEIN,mix(STEIN,(1,.95,.8),.4),mix(STEIN,(.7,.4,.3),.2))[k]); linie(c,hx,hy,X+w*1.28+s*.95,y-s*.72,6,SEIL); [aeg(c,X+w*1.28+s*(.20+.42*j),y,s,k+j+row,'zieh',t*8+j*1.4+k,geh=True,lean=.32) for j in range(2)]
                for j in range(3): u=(t*1.1+j/3)%1; kreis(c,X-10-70*u,y-8-26*u,10+22*u,(.96,.86,.64),.4*(1-u))
    elif i==4:
        wolken(c,t,(880,960)); rect(c,0,1318,W,24,mix(GRUEN,(.9,.8,.5),.25)); [palme(c,x,1340,h,t+k,.06*(-1)**k,k) for k,(x,h) in enumerate(((610,190),(690,230),(1010,210),(940,170),(20,180)))]
        g=C.LinearGradient(0,1340,0,1900); g.add_color_stop_rgb(0,.44,.66,.66); g.add_color_stop_rgb(.3,*NIL); g.add_color_stop_rgb(1,.08,.28,.38); c.set_source(g); c.rectangle(0,1340,W,700); c.fill(); r=random.Random(9); c.set_line_cap(C.LINE_CAP_ROUND)
        for k in range(50): v=r.random()**1.4; Y=1350+v*500; X=(r.uniform(0,1300)+t*40*(.3+v))%1300-110; linie(c,X,Y,X+20+70*v,Y,2+3*v,mix(NIL,(.9,1,.95),.4+.2*sin(t*2+k)))
        # Lastschiff
        x0=500-60+95*(t-2.2)*.55; y0=1610+6*sin(t*1.5); c.save(); c.translate(x0,y0); c.rotate(.008*sin(t*1.2)); c.translate(0,0)
        for k in range(3): block(c,-235+k*150,-38,132,104,KALK,.14)
        block(c,-165+75,-38-104,132,92,KALK,.14)
        aeg(c,300,-44,250,1,'zeig',t); aeg(c,-330,-58,250,2,'vor',t*2)
        linie(c,-330,-150,-450,110,14,(.74,.52,.30)); kreis(c,-455,112,24,(.74,.52,.30),1,2)
        c.set_source_rgb(*HOLZ); c.move_to(-470,-190); c.curve_to(-440,-60,-330,-44,-200,-38); c.line_to(250,-38); c.curve_to(380,-44,450,-80,490,-220); c.curve_to(510,-60,430,70,260,78); c.line_to(-220,78); c.curve_to(-400,70,-480,-50,-470,-190); c.fill()
        c.set_source_rgb(*mix(HOLZ,(1,.8,.5),.35)); c.set_line_width(12); c.move_to(-470,-190); c.curve_to(-440,-60,-330,-44,-200,-38); c.line_to(250,-38); c.curve_to(380,-44,450,-80,490,-220); c.stroke(); c.set_line_width(4); c.set_source_rgb(*mix(HOLZ,(0,0,0),.35)); [(c.move_to(-420+20*j,-20+28*j),c.curve_to(-200,4+26*j,240,4+26*j,430-20*j,-20+28*j),c.stroke()) for j in range(3)]
        for k in range(6): a=.55*sin(t*2.6); X=-250+k*100; linie(c,X,-34,X-60*a-25,118,11,(.74,.52,.30)); kreis(c,X-60*a-28,122,17,(.74,.52,.30),1,1.9)
        kreis(c,488,-222,20,LAPIS); kreis(c,-470,-192,18,LAPIS); c.restore(); c.set_source_rgba(.85,.97,.95,.5); [rect(c,x0-330+k*22,y0+80+k*10,640-44*k,4) for k in range(4)]
        # Papyrus am Ufer
        for k in range(15):
            X=-10+k*78+20*sin(k*3); 
            if 330<X<760: continue
            h=250+60*sin(k*2.3); s=12*sin(t*1.3+k); c.set_source_rgb(*mix(GRUEN,(.1,.3,.2),.3*(k%2))); c.set_line_width(9); c.move_to(X,1930); c.curve_to(X,1930-h*.5,X+s*.5,1930-h*.8,X+s,1930-h); c.stroke(); c.set_line_width(4); [(c.move_to(X+s,1930-h),c.line_to(X+s+70*sin(a),1930-h-60*cos(a)),c.stroke()) for a in[-1.3+j*.29 for j in range(10)]]
    elif i==5:
        [smoke(c,540,1700,t+k*3,(.55,.40,.40),.22,8,.5,20,k) for k in range(2)]; fl=.5+.05*sin(t*9)
        for k,(x,y,s,d,po,la) in enumerate(((140,1630,330,1,'sitz','brot'),(930,1630,330,-1,'sitz','krug'),(330,1600,300,1,'sitz','krug'),(740,1600,300,-1,'sitz','brot'))): aeg(c,x,y-.05*s,s,k,po,t*2.2+k,d,last=la,dark=.10)
        glow(c,540,1660,430,(1,.62,.22),fl); [linie(c,490+k*34,1722,590-k*34,1700,20,HOLZ) for k in range(4)]
        for k,(d,h) in enumerate(((0,130),(-32,90),(32,96),(-12,70),(14,60))): w=h*(1+.18*sin(t*11+k*2)); X=540+d; c.set_source_rgb(*((.95,.38,.14),(.96,.50,.16),(.96,.50,.16),(1,.80,.34),(1,.86,.45))[k]); c.move_to(X-h*.26,1704); c.curve_to(X-h*.32,1704-w*.5,X,1704-w*.6,X+6*sin(t*9+k),1704-w); c.curve_to(X+h*.08,1704-w*.6,X+h*.34,1704-w*.5,X+h*.26,1704); c.fill()
        c.set_source_rgb(.84,.66,.40); poly(c,[(130,1770),(950,1770),(1030,1870),(50,1870)]); [rect(c,90,1785+k*24,900,4,(.68,.48,.26)) for k in range(4)]
        for k,x in enumerate((190,290,390,690,790,890)): (brot(c,x,1840+8*(k%2),120) if k%3!=2 else krug(c,x,1850,180))
        [brot(c,x,1864,90) for x in(240,345,470,560,650,740,840)]
    elif i==6:
        e=ease(t/1.3); c.save(); c.translate(540,1590); c.scale(.92+.08*e,.92+.08*e); c.translate(-540,-1590)
        for k in range(10): a=-pi/2+(k-4.5)*.3+.06*sin(t*.5); c.set_source_rgba(1,1,.92,.16+.05*sin(t*2+k)); poly(c,[(540,990),(540+1100*cos(a-.05),990+1100*sin(a-.05)),(540+1100*cos(a+.05),990+1100*sin(a+.05))])
        wolken(c,t,(960,1060)); put(c,q.a)
        # Glanz laeuft ueber die helle Seite
        u=(t-1)/1.5
        if 0<u<1: c.save(); c.move_to(40,1590); c.line_to(540,990); c.line_to(680,1590); c.close_path(); c.clip(); X=0+900*u; c.set_source_rgba(1,1,1,.75); poly(c,[(X,1600),(X+200,980),(X+290,980),(X+90,1600)]); c.restore()
        s=.6+.4*sin(t*4); c.set_source_rgba(1,1,1,.95); [poly(c,[(540+R*s*cos(a),992+R*s*sin(a)),(540+8*cos(a+pi/2),992+8*sin(a+pi/2)),(540+8*cos(a-pi/2),992+8*sin(a-pi/2))]) for a,R in((0,90),(pi/2,90),(pi,90),(-pi/2,90))]; c.restore()
        duene(c,1605,SAND,8,1); koerner(c,1640,H,(.68,.5,.3)); 
        for k in range(7): aeg(c,70+k*157,1780+50*(k%2),(270,300)[k%2],k,'hoch' if k%3 else 'zeig',t*5+k,1 if k<4 else -1)
    elif i==7:
        wolken(c,t,(880,980),.9); birds(c,t,5,1000,(.25,.22,.3),50); duene(c,1575,SAND,8,1); koerner(c,1600,H,(.68,.5,.3))
        # Besucher von heute
        F2=[(.85,.30,.25),(.18,.46,.62),(.95,.78,.32),(.34,.56,.38),(.92,.92,.9),(.48,.36,.62)]
        for k in range(6):
            x=80+k*185; y=1740+45*(k%2); s=(270,310)[k%2]; hs=[(.91,.71,.57),(.50,.31,.20),(.78,.55,.38)][k%3]; c.save(); c.translate(x,y); c.scale(s if k<3 else -s,s); c.set_line_cap(C.LINE_CAP_ROUND)
            for g in(-1,1): linie(c,g*.06,-.45,g*.07,-.04,.10,(.24,.28,.42) if k%2 else (.62,.54,.42)); rect(c,g*.07-.05,-.04,.13,.04,(.95,.95,.95))
            rect(c,-.14,-.95,.28,.50,F2[k]); hoch=k in(0,3,5); up=.04*sin(t*3+k)
            for g in(-1,1):
                c.set_source_rgb(*mix(F2[k],(0,0,0),.15)); c.set_line_width(.075); c.move_to(g*.14,-.89); h1=((.26+g*.03,-1.10+up) if hoch else (g*.20,-.50)); c.line_to(*((.20+g*.04,-.80) if hoch else (g*.21,-.69))); c.stroke(); c.set_source_rgb(*hs); c.set_line_width(.06); c.move_to(*((.20+g*.04,-.80) if hoch else (g*.21,-.69))); c.line_to(*h1); c.stroke()
            if hoch: rect(c,.20,-1.20+up,.13,.085,(.12,.12,.15)); rect(c,.215,-1.185+up,.10,.055,(.55,.78,.92))
            kreis(c,-.01,-1.08,.105,((.20,.13,.10),(.10,.08,.08),(.55,.34,.18))[k%3],1,1.1); kreis(c,.02,-1.06,.078,hs,1,1.1); rect(c,-.12,-1.155,.26,.04,(.95,.92,.82)); kreis(c,.0,-1.155,.10,(.95,.92,.82),1,.65) ; [kreis(c,.03+g*.03,-1.06,.009,(.1,.06,.06)) for g in(-1,1)]; c.restore()
