from art import *
# Farbwelt: Petrol und Pflaume gegen Feuerorange, am Ende klares Morgenblau
SMOG=[(0,(.10,.20,.27)),(.36,(.24,.36,.41)),(.56,(.62,.50,.44)),(.72,(.95,.62,.34)),(1,(.95,.60,.32))]
NACHT=[(0,(.03,.05,.12)),(.45,(.07,.11,.22)),(.75,(.20,.17,.28)),(1,(.24,.17,.24))]
GLUT=[(0,(.10,.05,.13)),(.35,(.30,.10,.18)),(.58,(.74,.25,.15)),(.75,(.98,.58,.22)),(1,(.9,.45,.2))]
ASCHE=[(0,(.36,.42,.50)),(.45,(.62,.64,.68)),(.7,(.88,.80,.76)),(1,(.86,.78,.72))]
KLAR=[(0,(.18,.45,.66)),(.45,(.48,.74,.85)),(.75,(.86,.94,.92)),(1,(.9,.95,.9))]
PUTZ=[(.93,.86,.70),(.88,.78,.60),(.95,.90,.79),(.85,.73,.58),(.90,.80,.66)]
BALK=(.24,.15,.12); LAMP=(1,.80,.42); SKIN=(.90,.70,.56); HOLZ=(.45,.29,.18); STEIN=(.72,.67,.60); ZIEGEL=(.70,.33,.24)
spin=lambda a,b:(lambda t:a+(b-a)*ease(t/1.6))
SCENES=[
dict(say=[("Du wachst in London auf.",1),("Es ist acht Uhr früh.",1,"Es ist 8 Uhr früh."),("Das Jahr: sechzehnhundertsechsundsechzig.",1,"Das Jahr 1666.")],txt=["Du wachst in London auf.","Es ist 8 Uhr früh.","Das Jahr: 1666"],hl=2,min=6,sfx=['wind']),
dict(say=[("Seit ein Uhr nachts brennt es.",2,"Seit ein Uhr nachts brennt es."),("Es begann in einer Bäckerei.",1)],txt=["Seit 1 Uhr nachts","brennt es. Es begann","in einer Bäckerei."],hl=2,hours=spin(8,1),min=4.4),
dict(say=[("Der Bürgermeister sieht nach",2),("und geht wieder ins Bett.",1)],txt=["Der Bürgermeister","sieht nach und","geht wieder ins Bett."],hl=2,hours=spin(1,2),min=4.3),
dict(say=[("Schon über dreihundert Häuser sind verbrannt.",2,"Schon über 300 Häuser sind verbrannt."),("Der Wind treibt das Feuer weiter.",1)],txt=["Schon über 300 Häuser","sind verbrannt. Der Wind","treibt das Feuer weiter."],hl=0,hours=spin(2,8),sfx=['wind','rumble'],min=5.4),
dict(say=[("Viele retten sich in Boote auf dem Fluss.",2)],txt=["Viele retten sich in","Boote auf dem Fluss."],hl=1,hours=spin(8,12),sfx=['bells'],min=3.6),
dict(say=[("Der König lässt Häuser abreißen.",2),("Doch das Feuer ist schneller.",1)],txt=["Der König lässt","Häuser abreißen. Doch","das Feuer ist schneller."],hl=2,hours=spin(12,17),booms=[2.6],sfx=['rumble'],min=4.4),
dict(say=[("Am Dienstagabend",1),("brennt die Kathedrale Sankt Paul.",2,"brennt die Kathedrale St. Paul.")],txt=["Am Dienstagabend","brennt die Kathedrale","Sankt Paul."],hl=2,hours=spin(17,20.5),sfx=['rumble'],min=4.4),
dict(say=[("Ganze Häuserreihen werden gesprengt.",2),("Am Mittwoch ist es vorbei.",1)],txt=["Ganze Häuserreihen","werden gesprengt.","Am Mittwoch ist es vorbei."],hl=0,hours=spin(20.5,27),booms=[.9,2.0],min=4.4),
dict(say=[("Über dreizehntausend Häuser sind zerstört.",2,"Über 13.000 Häuser sind zerstört."),("Rund hunderttausend sind obdachlos.",1,"Rund 100.000 sind obdachlos.")],txt=["Über 13.000 Häuser","sind zerstört. Rund","100.000 sind obdachlos."],hl=0,hours=spin(3,8),sfx=['wind'],min=5.6),
dict(say=[("Dann baut London neu.",1),("Diesmal aus Ziegeln und Stein.",2)],txt=["Dann baut London neu.","Diesmal aus Ziegeln","und Stein."],hl=1,sfx=['bells'],min=4.5),
]

def rect(c,x,y,w,h,col=None,a=1):
    if col: c.set_source_rgba(*col,a)
    c.rectangle(x,y,w,h); c.fill()
def kreis(c,x,y,r,col=None,a=1,sy=1):
    if col: c.set_source_rgba(*col,a)
    c.save(); c.translate(x,y); c.scale(1,sy); c.arc(0,0,r,0,2*pi); c.restore(); c.fill()
def flamme(c,x,b,h,t,seed=0,wind=.25,a=1):
    "Flammenbuendel; b=Fuss, h=Hoehe"
    r=random.Random(seed)
    Z=[(r.uniform(-.34,.34),r.uniform(.55,1),r.uniform(.17,.27),r.uniform(0,6)) for _ in range(5)]
    for col,k in(((.80,.20,.10),1),((.97,.48,.12),.74),((1,.82,.34),.45)):
        c.set_source_rgba(*col,a)
        for dx,hh,w,f in Z:
            H1=h*hh*k*(1+.13*sin(t*8+f)+.07*sin(t*15+f*2)); X=x+dx*h*.85; W1=w*h*(.55+.45*k); s=h*k*(wind+.10*sin(t*6+f)); 
            c.move_to(X-W1*.7,b); c.curve_to(X-W1*1.3,b-H1*.35,X-W1*.1+s*.2,b-H1*.55,X+s,b-H1)
            c.curve_to(X+W1*.35+s*.6,b-H1*.6,X+W1*1.35,b-H1*.4,X+W1*.7,b); c.curve_to(X+W1*.45,b+h*.15*k,X-W1*.45,b+h*.15*k,X-W1*.7,b); c.close_path(); c.fill()
def funken(c,t,n=60,y0=850,y1=1700,v=330,seed=3,x0=-60):
    r=random.Random(seed)
    for k in range(n):
        s=r.uniform(.5,1.4); x=x0+(r.uniform(0,1250)+t*v*s)%1250; y=r.uniform(y0,y1)+40*sin(t*3+k)-((t*60*s+k*31)%200)*.6
        kreis(c,x,y,r.uniform(2,6),(1,r.uniform(.55,.9),.3),.55+.4*sin(t*9+k))
def qualm(c,x,y,t,s=1,n=16,wind=1,dark=(.16,.17,.22),warm=(.62,.30,.20),seed=0,a=.85):
    "dichte Rauchsaeule aus Ballen"
    r=random.Random(seed); P=[]
    for i in range(n): p=(t*.06+i/n)%1; P.append((p,r.uniform(-1,1),r.uniform(.8,1.25)))
    for p,q,m in sorted(P):
        R0=(38+130*p)*s*m; X=x+wind*s*430*p*p+q*60*s*p; Y=y-p*620*s; f=a*min(1,p*8)*min(1,(1-p)*2.5)
        kreis(c,X,Y,R0,mix(warm,dark,min(1,p*1.7)),f); kreis(c,X-R0*.22,Y-R0*.25,R0*.66,mix(mix(warm,dark,min(1,p*1.7)),(1,1,1),.07),f*.7)
def fach(c,x,b,w,n,fh,seed=0,lit=.3,dark=0,tint=(.05,.06,.13),art='fach'):
    "Haus um 1666, Giebel nach vorn, Stockwerke kragen vor; x=Mitte, b=Fuss. art: fach oder ziegel"
    D=lambda q:mix(q,tint,dark); r=random.Random(seed); P=D(PUTZ[seed%5] if art=='fach' else mix(ZIEGEL,(.85,.5,.35),(seed%3)*.2)); B=D(BALK if art=='fach' else (.93,.89,.80)); lw=w*.035
    for k in range(n):
        wk=w*(1+.09*k) if art=='fach' else w; y=b-k*fh; x0=x-wk/2; rect(c,x0,y-fh,wk,fh+1,P); c.set_source_rgb(*B); c.set_line_width(lw)
        if art=='fach':
            rect(c,x0-3,y-fh,wk+6,lw*1.3); rect(c,x0-3,y-lw,wk+6,lw*1.2)
            for u in(0,.36,.64,1): c.move_to(x0+lw/2+(wk-lw)*u,y); c.line_to(x0+lw/2+(wk-lw)*u,y-fh); c.stroke()
            if k: c.move_to(x0+lw,y-fh*.1); c.line_to(x0+wk*.35,y-fh*.42); c.move_to(x0+wk-lw,y-fh*.1); c.line_to(x0+wk*.65,y-fh*.42); c.stroke()
            rect(c,x0-6,y-2,wk+12,lw*.9,mix(B,(0,0,0),.35))
        else:
            rect(c,x0,y-fh,wk,lw*1.2)
            c.set_source_rgba(*mix(P,(0,0,0),.25),.5); c.set_line_width(1.5)
            for j in range(1,int(fh/13)): c.move_to(x0,y-j*13); c.line_to(x0+wk,y-j*13); c.stroke()
            [rect(c,x0+u,y-fh,lw*1.3,fh,B) for u in(0,wk-lw*1.3)]
        if k==0:
            rect(c,x-w*.40,b-fh*.74,w*.24,fh*.74,D((.33,.20,.14))); rect(c,x-w*.40,b-fh*.78,w*.24,fh*.05,B); kreis(c,x-w*.20,b-fh*.36,w*.014,D((.85,.68,.3))); F=[(x+.02*w,.36)]
        else: F=[(x0+wk*.09,.20),(x0+wk*.40,.20),(x0+wk*.71,.20)]
        for fx,ff in F:
            Wf=wk*ff; Hf=fh*.46; Y=y-fh*.80; on=r.random()<lit; rect(c,fx-4,Y-4,Wf+8,Hf+8,B); rect(c,fx,Y,Wf,Hf,LAMP if on else D((.30,.42,.47))); c.set_source_rgba(*mix(B,(0,0,0),.1),.8); c.set_line_width(max(1.2,w*.007)); c.save(); c.rectangle(fx,Y,Wf,Hf); c.clip(); g=Wf/ (3 if ff<.3 else 5)
            for j in range(-6,12): c.move_to(fx+j*g,Y); c.line_to(fx+j*g+Hf*.7,Y+Hf); c.move_to(fx+j*g,Y); c.line_to(fx+j*g-Hf*.7,Y+Hf)
            c.stroke(); c.restore(); rect(c,fx+Wf/2-2,Y,4,Hf,B)
    wk=w*(1+.09*(n-1)) if art=='fach' else w; y=b-n*fh; h=wk*.72; c.set_source_rgb(*P); poly(c,[(x-wk/2,y+1),(x,y-h),(x+wk/2,y+1)])
    if art=='fach':
        c.set_source_rgb(*B); c.set_line_width(lw); c.move_to(x,y); c.line_to(x,y-h); c.move_to(x-wk*.27,y); c.line_to(x-wk*.27,y-h*.42); c.move_to(x+wk*.27,y); c.line_to(x+wk*.27,y-h*.42); c.move_to(x-wk*.27,y-h*.42); c.line_to(x+wk*.27,y-h*.42); c.stroke()
    else: kreis(c,x,y-h*.36,wk*.10,B); kreis(c,x,y-h*.36,wk*.075,D((.30,.42,.47)))
    rect(c,x+wk*.24,y-h*.98,wk*.11,h*.62,D((.50,.27,.21))); rect(c,x+wk*.225,y-h*1.0,wk*.14,h*.06,D((.38,.2,.17)))
    c.set_source_rgb(*D((.42,.22,.17) if art=='fach' else (.33,.36,.42))); d=wk*.075; poly(c,[(x-wk/2-d,y+d*.7),(x,y-h-d*1.1),(x+wk/2+d,y+d*.7),(x+wk/2+d*.1,y+d*.7),(x,y-h+d*.35),(x-wk/2-d*.1,y+d*.7)])
def zeile(c,x0,x1,b,w,seed,**k):
    r=random.Random(seed); x=x0; j=0
    while x<x1: w1=w*r.uniform(.85,1.12); fach(c,x+w1/2,b,w1*.88,r.choice((2,2,3)),w*r.uniform(.46,.54),seed*7+j,**k); x+=w1; j+=1
def paul(c,x,b,s,col,win,hell=.10):
    "Alt-St. Paul um 1666: langes Schiff, stumpfer Vierungsturm ohne Spitze; x=Turmmitte, s=Laenge"
    u=s/100; hi=mix(col,(1,1,1),hell); lo=mix(col,(0,0,0),.22)
    for x0,x1 in((-50,-7),(7,48)):
        c.set_source_rgb(*lo); poly(c,[(x+x0*u,b-24*u),(x+(x0+1.5)*u,b-31*u),(x+(x1-1.5)*u,b-31*u),(x+x1*u,b-24*u)]); rect(c,x+x0*u,b-24*u,(x1-x0)*u,24*u,col); rect(c,x+x0*u,b-13*u,(x1-x0)*u,1.2*u,hi)
        n=6; d=(x1-x0)/n
        for k in range(n):
            X=x+(x0+d*(k+.5))*u
            for y0,h,w in((-2,8,1.5),(-15,6,1.3)): c.set_source_rgb(*win); c.move_to(X-w*u,b+y0*u); c.line_to(X-w*u,b+(y0-h*.6)*u); c.curve_to(X-w*u,b+(y0-h*.9)*u,X,b+(y0-h)*u,X,b+(y0-h-1)*u); c.curve_to(X,b+(y0-h)*u,X+w*u,b+(y0-h*.9)*u,X+w*u,b+(y0-h*.6)*u); c.line_to(X+w*u,b+y0*u); c.fill()
        for k in range(n+1): X=x+(x0+d*k)*u; rect(c,X-.9*u,b-26*u,1.8*u,26*u,hi); c.set_source_rgb(*hi); poly(c,[(X-1.1*u,b-26*u),(X,b-30*u),(X+1.1*u,b-26*u)])
    rect(c,x-7*u,b-52*u,14*u,52*u,col); rect(c,x-7*u,b-52*u,3*u,52*u,hi); rect(c,x+4.6*u,b-52*u,2.4*u,52*u,lo)
    for k in range(5): rect(c,x+(-7.6+k*3.3)*u,b-54.5*u,2*u,3*u,col)
    rect(c,x-7.8*u,b-52.5*u,15.6*u,1.3*u,hi)
    for X in(-2,2):
        for y0,h in((-36,11),(-24,8)): c.set_source_rgb(*win); X1=x+X*u; c.move_to(X1-1.2*u,b+y0*u); c.line_to(X1-1.2*u,b+(y0-h*.7)*u); c.line_to(X1,b+(y0-h)*u); c.line_to(X1+1.2*u,b+(y0-h*.7)*u); c.line_to(X1+1.2*u,b+y0*u); c.fill()
def mensch(c,x,y,s,k=0,dame=None,ph=0,geh=False,dir=1,dark=0,arm='ab',last=None,sitz=False):
    "Menschen um 1666; arm: ab, hoch, zieh"
    D=lambda q:mix(q,(.07,.06,.13),dark); dame=(k%3==1) if dame is None else dame
    co=D([(.20,.36,.42),(.62,.24,.24),(.35,.26,.40),(.30,.40,.28),(.72,.50,.25),(.25,.28,.42),(.50,.33,.26)][k%7]); W0=D((.95,.92,.84))
    c.save(); c.translate(x,y-(abs(sin(ph))*s*.03 if geh else 0)); c.scale(s*dir,s); c.set_line_cap(C.LINE_CAP_ROUND); u=sin(ph)*.14 if geh else .05
    if dame:
        c.set_source_rgb(*co); c.move_to(-.08,-.62); c.curve_to(-.24,-.5,-.25,-.2,-.25,0); c.line_to(.25,0); c.curve_to(.25,-.2,.24,-.5,.08,-.62); c.fill(); c.set_source_rgb(*W0); poly(c,[(-.09,-.56),(.09,-.56),(.13,-.12),(-.13,-.12)])
        c.set_source_rgb(*mix(co,(0,0,0),.12)); poly(c,[(-.13,-.94),(.13,-.94),(.08,-.6),(-.08,-.6)])
    else:
        c.set_line_width(.075)
        for q in(-1,1):
            c.set_source_rgb(*D((.86,.82,.72))); c.move_to(q*.06,-.3); c.line_to(q*(.06+u*.8),-.05); c.stroke(); rect(c,q*(.06+u*.8)-.05,-.05,.13,.05,D((.13,.10,.10)))
        c.set_source_rgb(*mix(co,(0,0,0),.3)); poly(c,[(-.14,-.5),(.14,-.5),(.15,-.24),(-.15,-.24)])
        c.set_source_rgb(*co); c.move_to(-.13,-.95); c.line_to(.13,-.95); c.line_to(.19,-.36); c.line_to(-.19,-.36); c.close_path(); c.fill(); rect(c,-.008,-.92,.016,.52,mix(co,(0,0,0),.3))
    c.set_source_rgb(*mix(co,(0,0,0),.2)); c.set_line_width(.075)
    for q in(-1,1):
        c.move_to(q*.12,-.88)
        if arm=='hoch': c.line_to(.2+q*.04,-1.1); c.line_to(.17+q*.05,-1.28); hd=(.17+q*.05,-1.30)
        elif arm=='zieh': c.line_to(.26,-.74); c.line_to(.42+q*.06,-.86); hd=(.44+q*.06,-.87)
        elif last: c.line_to(q*.17,-.68); c.line_to(q*.10+.06,-.60); hd=(q*.10+.06,-.6)
        else: c.line_to(q*.19,-.68); c.line_to(q*.18+(u*.5 if geh else 0),-.50); hd=(q*.18+(u*.5 if geh else 0),-.48)
        c.stroke(); kreis(c,*hd,.036,D(SKIN)); c.set_source_rgb(*mix(co,(0,0,0),.2))
    if last=='kiste': rect(c,-.17,-.82,.34,.24,D(HOLZ)); rect(c,-.17,-.73,.34,.03,D((.3,.18,.11))); rect(c,-.03,-.75,.06,.07,D((.85,.68,.3)))
    if last=='buendel': kreis(c,.02,-.68,.16,D((.80,.72,.58)),1,.85); c.set_source_rgb(*D((.80,.72,.58))); poly(c,[(-.04,-.80),(-.1,-.92),(.12,-.92),(.07,-.80)])
    c.set_source_rgb(*W0); poly(c,[(-.10,-.95),(.10,-.95),(.05,-.85),(-.05,-.85)])
    H0=D([(.30,.18,.10),(.55,.36,.18),(.14,.10,.09)][k%3])
    if not dame: kreis(c,0,-1.05,.115,H0,1,1.05)
    rect(c,-.03,-.99,.06,.06,D(SKIN)); kreis(c,.01,-1.07,.08,D(SKIN),1,1.15)
    if dame: c.set_source_rgb(*W0); c.arc(0,-1.09,.10,pi*.92,2.05*pi); c.fill(); kreis(c,-.05,-1.05,.065)
    else: kreis(c,0,-1.135,.19,D((.16,.13,.14)),1,.2); rect(c,-.09,-1.27,.18,.13,D((.16,.13,.14))); rect(c,-.09,-1.165,.18,.03,D((.72,.26,.2)))
    [kreis(c,.01+q*.03,-1.075,.009,D((.18,.12,.1))) for q in(-1,1)]
    c.restore()
def fluss(c,y,t,hi,col):
    g=C.LinearGradient(0,y,0,H); g.add_color_stop_rgb(0,*hi); g.add_color_stop_rgb(.4,*col); g.add_color_stop_rgb(1,*mix(col,(0,0,0),.4)); c.set_source(g); c.rectangle(0,y,W,H-y); c.fill(); r=random.Random(9); c.set_line_cap(C.LINE_CAP_ROUND)
    for k in range(80):
        v=r.random()**1.6; Y=y+8+v*(H-y); w=(16+120*v)*r.uniform(.6,1.3); X=(r.uniform(0,1300)+t*34*(.3+v))%1300-110; c.set_source_rgba(*mix(hi,(1,.9,.7),.4),.2+.35*abs(sin(t*1.2+k))); c.set_line_width(1.5+4*v); c.move_to(X,Y); c.line_to(X+w,Y); c.stroke()
def kahn(c,x,y,s,t,k,dark=0):
    "Themsekahn mit Leuten, Gepaeck und Ruderer"
    D=lambda q:mix(q,(.07,.06,.13),dark); c.save(); c.translate(x,y+s*.012*sin(t*2+k)); c.rotate(.02*sin(t*1.6+k)); c.scale(s,s)
    rect(c,-.33,-.31,.17,.15,D(HOLZ)); rect(c,-.33,-.26,.17,.02,D((.28,.17,.1))); kreis(c,-.09,-.23,.08,D((.80,.72,.58)))
    if k==0: rect(c,.24,-.25,.17,.05,D((.55,.20,.17))); rect(c,.25,-.215,.15,.018,D((.95,.92,.84))); [rect(c,.255+j*.02,-.215,.006,.011,D((.1,.1,.1))) for j in range(7)]
    mensch(c,.02,-.0,.36,k+1,True,dark=dark); mensch(c,.13,.0,.38,k+3,False,dark=dark); mensch(c,-.38,-.05,.34,k+2,False,arm='zieh',dark=dark,ph=t*2)
    a=sin(t*2.2+k)*.05; c.set_source_rgb(*D((.78,.60,.38))); c.set_line_width(.016); c.move_to(-.24,-.32); c.line_to(-.40+a,.10); c.stroke()
    c.set_source_rgb(*D((.50,.32,.19))); c.move_to(-.58,-.24); c.curve_to(-.5,-.02,-.4,.03,-.28,.03); c.line_to(.3,.03); c.curve_to(.42,.03,.52,-.02,.6,-.26); c.curve_to(.3,-.13,-.3,-.13,-.58,-.24); c.fill()
    c.set_source_rgb(*D((.74,.52,.32))); c.set_line_width(.02); c.move_to(-.58,-.24); c.curve_to(-.3,-.13,.3,-.13,.6,-.26); c.stroke(); c.set_source_rgb(*D((.34,.21,.13))); c.set_line_width(.008); c.move_to(-.52,-.12); c.curve_to(-.3,-.04,.3,-.04,.54,-.13); c.stroke(); c.restore()
def pflaster(c,y,col):
    rect(c,0,y,1400,H-y,col); r=random.Random(5)
    for j in range(14):
        h=16+j*4; yy=y+8+j*17+j*j*1.6; 
        for k in range(26): kreis(c,(k+.5*(j%2))*(48+j*5)-30,yy,20+j*2.1,mix(col,r.choice([(0,0,0),(1,.9,.8)]),r.uniform(.04,.16)),1,.42)
def ruine(c,x,b,s,seed,col):
    r=random.Random(seed); c.set_source_rgb(*col); pts=[(x,b)]; n=6
    for k in range(n+1): pts.append((x+s*k/n,b-s*r.uniform(.35,1.0)*(1 if k in(0,n) else .62)))
    poly(c,pts+[(x+s,b)]); rect(c,x+s*.62,b-s*1.35,s*.17,s*1.36,mix(col,(0,0,0),.12)); rect(c,x+s*.2,b-s*.42,s*.2,s*.26,mix(col,(1,.9,.85),.45))
def setup(i):
    q=leer(); c=q.c
    if i==0:
        sky(c,W,H,SMOG); glow(c,800,1330,560,(1,.72,.35),.9)
        def stadt(c):
            paul(c,330,1500,620,(.40,.38,.44),(.24,.25,.33)); zeile(c,-20,1500,1560,130,3,dark=.45,lit=.1,tint=(.30,.26,.33)); zeile(c,-60,1500,1720,190,8,dark=.12,lit=.12)
        q.a=L(1500,H,stadt)
        def room(c):
            for k in range(12): rect(c,k*116,0,112,H,mix((.17,.30,.34),(0,0,0),(k%3)*.06)); 
            c.set_source_rgb(.10,.19,.22); [ (c.rectangle(k*116+110,0,6,H),c.fill()) for k in range(12)]
            c.set_operator(C.OPERATOR_CLEAR); c.rectangle(300,890,700,740); c.fill(); c.set_operator(C.OPERATOR_OVER); w=(.42,.26,.17)
            for a in((258,848,784,46),(258,860,46,790),(996,860,46,790),(634,890,30,740)): rect(c,*a,w)
            rect(c,220,1630,860,52,(.52,.33,.21)); rect(c,220,1682,860,14,(.28,.17,.11)); rect(c,0,1810,1300,200,(.27,.17,.13))
            rect(c,800,1500,120,18,(.80,.62,.30)); kreis(c,860,1622,62,(.80,.62,.30),1,.25); rect(c,846,1540,28,84,(.80,.62,.30)); kreis(c,860,1540,40,(.66,.49,.22),1,.3); rect(c,846,1440,28,100,(.95,.91,.78)); c.set_source_rgb(.2,.15,.12); c.set_line_width(4); c.move_to(860,1440); c.line_to(860,1424); c.stroke()
        def room2(c):
            room(c); c.set_operator(C.OPERATOR_CLEAR); c.rectangle(800,1500,46,18); c.rectangle(874,1500,46,18); c.fill()
        q.f=L(1300,H,room2)
    if i==1:
        sky(c,W,H,NACHT); r=random.Random(4); [kreis(c,r.uniform(0,W),r.uniform(0,1050),r.uniform(1,3.2),CREAM,r.uniform(.3,.8)) for _ in range(90)]
        def gasse(c):
            zeile(c,-40,1300,1500,210,21,dark=.72,lit=.05); fach(c,95,1650,330,2,300,4,.0,.55); fach(c,1130,1650,330,3,265,6,.0,.55)
            fach(c,600,1660,450,2,285,1,0,.22); pflaster(c,1650,(.22,.20,.28))
        q.a=L(1300,H,gasse)
    if i==2:
        c.set_source_rgb(.20,.13,.22); c.paint(); [rect(c,k*90,0,45,H,(.23,.15,.25)) for k in range(12)]
        rect(c,0,1690,W,300,(.30,.19,.15)); rect(c,0,1690,W,12,(.45,.29,.21))
        rect(c,70,900,330,470,(.36,.22,.16)); rect(c,95,925,280,420,(.10,.12,.24)); q.w=L(280,420,lambda c:(sky(c,280,420,[(0,(.08,.09,.2)),(.6,(.45,.17,.2)),(1,(.98,.55,.2))]),zeile(c,-20,320,440,80,5,dark=.85,lit=0)))
    if i==3:
        sky(c,W,H,SMOG); glow(c,250,1300,750,(1,.62,.25),.95)
        q.b=L(1500,H,lambda c:zeile(c,-30,1500,1480,150,31,dark=.62,lit=0,tint=(.25,.12,.14))); q.a=L(1500,H,lambda c:(zeile(c,-60,1500,1690,300,12,dark=.06,lit=0),pflaster(c,1688,(.42,.34,.33))))
    if i==4:
        sky(c,W,H,SMOG); glow(c,300,1230,650,(1,.66,.3),.95)
        def ufer(c):
            paul(c,900,1300,420,(.42,.37,.42),(.26,.24,.32)); zeile(c,-20,1400,1330,95,41,dark=.55,lit=0,tint=(.28,.17,.2))
            # London Bridge mit Haeusern
            for k in range(9): c.set_source_rgb(.46,.41,.40); poly(c,[(k*160-30,1470),(k*160-22,1360),(k*160+42,1360),(k*160+50,1470)])
            c.set_source_rgb(.55,.49,.46); c.rectangle(-20,1335,1440,60)
            for k in range(9): c.new_sub_path(); c.arc_negative(k*160+90,1420,56,0,pi); c.close_path()
            c.set_fill_rule(C.FILL_RULE_EVEN_ODD); c.fill(); c.set_fill_rule(C.FILL_RULE_WINDING)
            for k in range(11):
                if k not in(5,): fach(c,40+k*118,1338,98,2,62,50+k,0,.12)
        q.a=L(1400,H,ufer)
    if i==5:
        sky(c,W,H,SMOG); glow(c,980,1250,600,(1,.6,.25),.95)
        q.b=L(1300,H,lambda c:(rect(c,0,1500,1300,200,(.30,.20,.21)),zeile(c,-30,1300,1590,190,61,dark=.55,lit=0,tint=(.25,.12,.14)))); q.h=L(700,1100,lambda c:fach(c,350,1000,400,2,270,2,0,.05)); q.v=L(1300,H,lambda c:(fach(c,1080,1650,330,2,280,9,0,.12),pflaster(c,1648,(.42,.35,.34))))
    if i==6:
        sky(c,W,H,GLUT); glow(c,540,1250,800,(1,.6,.22),1); q.a=L(1300,H,lambda c:paul(c,640,1530,1080,(.33,.19,.22),(1,.70,.28),.07)); q.f=L(1400,H,lambda c:(zeile(c,-30,1400,1700,150,71,dark=.86,lit=0,tint=(.13,.05,.10)),rect(c,0,1690,1400,300,(.11,.05,.10))))
    if i==7:
        sky(c,W,H,[(0,(.10,.12,.24)),(.4,(.28,.26,.40)),(.62,(.72,.48,.44)),(.78,(.96,.72,.48)),(1,(.9,.6,.4))]); glow(c,160,1350,500,(1,.6,.25),.9)
        q.b=L(1300,H,lambda c:(rect(c,0,1500,1300,200,(.31,.25,.33)),zeile(c,-30,1300,1590,160,81,dark=.55,lit=0,tint=(.25,.18,.28)))); q.g=L(1300,H,lambda c:pflaster(c,1640,(.36,.32,.38))); q.h=[L(500,900,lambda c,k=k:fach(c,250,850,270,2,215,k+3,0,.1)) for k in range(3)]
    if i==8:
        sky(c,W,H,ASCHE); glow(c,760,1200,500,(1,.93,.82),.8)
        def tr(c):
            paul(c,560,1370,560,(.56,.53,.56),(.80,.74,.72)); c.set_source_rgb(.79,.75,.73); r=random.Random(3)
            for x in(300,420,700,790): poly(c,[(x-40,1190),(x,1255),(x+45,1190)])
            for k in range(13): ruine(c,k*115-20,1430,95,k,mix((.50,.47,.51),(.62,.57,.58),r.random()))
            rect(c,0,1425,1500,600,(.50,.46,.48)); [ruine(c,k*230-60,1530,120,k+30,(.38,.35,.40)) for k in range(7)]; c.set_source_rgb(.60,.60,.46); c.move_to(0,H); [c.line_to(x,1535+14*sin(x/140)) for x in range(0,1512,12)]; c.line_to(1500,H); c.fill()
        q.a=L(1500,H,tr)
    if i==9:
        sky(c,W,H,KLAR); glow(c,250,1050,420,(1,.96,.8),.8)
        def neu(c):
            zeile(c,-20,1500,1500,140,91,art='ziegel',dark=.35,lit=0,tint=(.62,.75,.80)); [fach(c,170+k*330,1660,280,2+(k%2),225,k+1,.1,0,art='ziegel') for k in(0,1,3)]
            pflaster(c,1658,(.66,.62,.56))
        q.a=L(1500,H,neu)
        def bau(c):
            # Rohbau mit Geruest
            rect(c,40,430,280,270,ZIEGEL); c.set_source_rgba(.45,.18,.13,.6); c.set_line_width(2); [ (c.move_to(40,430+j*14),c.line_to(320,430+j*14),c.stroke()) for j in range(20)]
            for x in(75,215): rect(c,x-6,490,82,122,(.93,.89,.80)); rect(c,x,496,70,110,(.36,.26,.24))
        q.h=L(400,720,bau)
    return q
def draw(q,i,t,p,c,F):
    if i==0:
        qualm(c,760,1420,t+6,1.05,18,.55,seed=2); qualm(c,930,1440,t+2,.9,14,.5,seed=5); put(c,q.a,-120-40*p)
        for k,x in enumerate((640,770,900)): flamme(c,x-40*p,1590,120+20*k,t+k,k)
        funken(c,t,26,1050,1500,90); z=1+.08*p*p; c.translate(540,1300); c.scale(z,z); c.translate(-650,-1300); put(c,q.f); o=ease((t-.2)/1.5)
        for d in(-1,1):   # Bleiglasfluegel gehen auf
            w=332*(1-o*.80); x=650+d*346; X=lambda u:x-d*w*u; c.set_source_rgba(.55,.72,.72,.45); poly(c,[(X(0),896),(X(1),896-22*o),(X(1),1624+22*o),(X(0),1624)]); c.save(); c.move_to(X(0),896); c.line_to(X(1),896-22*o); c.line_to(X(1),1624+22*o); c.line_to(X(0),1624); c.clip(); c.set_source_rgb(.16,.17,.2); c.set_line_width(4)
            for j in range(-8,10): c.move_to(X(0),900+j*92); c.line_to(X(1),900+j*92+410); c.move_to(X(0),900+j*92+410); c.line_to(X(1),900+j*92)
            c.stroke(); c.restore(); c.set_source_rgb(.34,.21,.14); c.set_line_width(16); c.move_to(X(0),896); c.line_to(X(1),896-22*o); c.line_to(X(1),1624+22*o); c.line_to(X(0),1624); c.stroke()
    elif i==1:
        g=ease(t/3.2); qualm(c,640,1010,t+8,.55+.15*g,12,.5,(.13,.13,.2),(.42,.2,.18),a=.7*g); z=1+.07*p; c.translate(560,1400); c.scale(z,z); c.translate(-560,-1400); put(c,q.a,-40)
        glow(c,625,1500,430*(.5+.5*g),(1,.62,.22),.75+.08*sin(t*11)); rect(c,569,1432,162,131,(1,.72,.28),.92); flamme(c,650,1545,140+50*g,t,1,.05); c.set_source_rgb(.16,.09,.09); rect(c,646,1428,8,136); rect(c,562,1557,176,13)
        for k,(x,h) in enumerate(((410,120),(560,140),(710,130))): flamme(c,x,1262,h*max(0,(g-.25-.12*k)*1.6),t+k,k+3,.15) if g>.27+.12*k else None
        # Schild mit Brotlaib
        a=.07*sin(t*2.2); c.set_source_rgb(.12,.09,.10); c.set_line_width(12); c.move_to(320,1290); c.line_to(170,1290); c.stroke(); c.save(); c.translate(235,1290); c.rotate(a); c.set_line_width(5); [ (c.move_to(d,0),c.line_to(d,40),c.stroke()) for d in(-50,50)]; rect(c,-88,38,176,128,(.28,.17,.12)); rect(c,-78,48,156,108,(.92,.82,.60)); kreis(c,0,104,58,(.70,.42,.18),1,.56); c.set_source_rgb(.93,.72,.40); c.set_line_width(7); [ (c.move_to(d-10,86),c.line_to(d+8,118),c.stroke()) for d in(-26,0,26)]; c.restore()
        funken(c,t,int(34*g),900,1500,70)
    elif i==2:
        put(c,q.w,95,925); [flamme(c,150+k*80,1352,90+20*(k%2),t+k,k,.1) for k in range(3)]; rect(c,228,925,14,420,(.36,.22,.16)); rect(c,95,1125,280,12,(.36,.22,.16)); rect(c,55,1345,360,28,(.45,.28,.2)); glow(c,235,1200,420,(1,.55,.2),.35+.06*sin(t*10))
        # Himmelbett
        R=(.55,.14,.18); rect(c,440,1430,620,230,(.38,.22,.15)); rect(c,430,1650,30,60,(.28,.16,.11)); rect(c,1030,1650,30,60,(.28,.16,.11)); rect(c,1010,930,60,740,(.33,.19,.13)); rect(c,960,1200,60,240,(.42,.25,.17)); rect(c,450,1380,560,80,(.93,.90,.84))
        lie=ease((t-1.5)/1.0); kreis(c,900,1350,92,(.97,.95,.90),1,.6)
        c.save(); c.translate(845,1400); c.rotate(-(1-lie)*.95); # Oberkoerper: sitzt, dann liegt
        c.set_source_rgb(.93,.91,.88); c.move_to(-150,30); c.curve_to(-120,-70,-60,-80,0,-70); c.line_to(20,-60); c.line_to(20,10); c.line_to(-60,40); c.fill(); rect(c,0,-55,50,42,SKIN); kreis(c,68,-42,56,SKIN)
        c.set_source_rgb(*(.86,.84,.92)); c.move_to(62,-98); c.curve_to(110,-104,136,-70,128,-14); c.curve_to(150,-60,185,-40,196,6); c.curve_to(200,-70,160,-118,62,-98); c.fill(); kreis(c,197,10,16,(.70,.22,.22)); c.set_source_rgb(.45,.33,.26); c.set_line_width(5)
        kreis(c,42,-92,9,SKIN)
        if lie>.6: c.arc(44,-62,9,-.3*pi,.9*pi); c.stroke()
        else: kreis(c,40,-62,6,(.2,.13,.1))
        kreis(c,30,-34,11,(.55,.38,.28),1,1.3); c.restore()
        d=ease((t-1.8)/.9); c.set_source_rgb(.23,.42,.48); c.move_to(450,1470); c.curve_to(450,1370,520,1330,600,1335); c.curve_to(680,1320,740,1330+40*(1-d),800-30*(1-d),1360+30*(1-d)); c.line_to(815,1480); c.line_to(815,1560); c.line_to(450,1560); c.fill(); c.set_source_rgb(.90,.70,.35); [kreis(c,490+k*62,1500-(k%2)*55,9) for k in range(6)]
        rect(c,400,880,690,70,R); c.set_source_rgb(.90,.70,.35); [kreis(c,425+k*58,952,11) for k in range(12)]
        c.set_source_rgb(*mix(R,(0,0,0),.12)); c.move_to(960,940); c.curve_to(1000+8*sin(t),1200,970,1300,1010,1640); c.line_to(W,1640); c.line_to(W,940); c.fill(); rect(c,430,930,26,740,(.33,.19,.13))
        if lie>.95:
            for k in range(3):
                u=((t-2.4)*.5+k/3)%1; text(c,'Z',800-60*u+k*8,1280-190*u,40+46*u,CREAM,.8*(1-u)*min(1,u*5))
        kreis(c,300,1640,0.1); rect(c,230,1560,120,150,(.36,.22,.16)); rect(c,215,1548,150,20,(.47,.3,.2)); rect(c,280,1480,22,70,(.95,.91,.78)); L0=1-lie
        if L0>.05: glow(c,291,1455,150,LAMP,.6*L0); kreis(c,291,1460,11,(1,.85,.45),L0,1.9)
        else: smoke(c,291,1470,t,(.7,.68,.75),.25,6,.25,20)
    elif i==3:
        for k,(x,s) in enumerate(((-40,1.2),(260,1.15),(560,1.0))): qualm(c,x,1390,t+k*5,s,15,1.1,seed=k)
        put(c,q.b,-120-60*p); [flamme(c,40+k*125-60*p,1400-(k%3)*36,210-k*12,t+k*1.3,k,.45) for k in range(7)]
        [flamme(c,40+k*205-120*p,1420,(430+40*(k%2))*ease((t-.1-k*.6)/1.3),t+k*2,k+20,.35) for k in range(5) if t>.15+k*.6]
        put(c,q.a,-60-130*p)
        for k in range(5):
            on=ease((t-.2-k*.75)/1.2)
            if on>0: X=30+k*210-130*p*.9; flamme(c,X,1470,130*on,t+k*2,k+60,.3); flamme(c,X+95,1610,120*on,t+k,k+40,.3); glow(c,X,1400,330,(1,.55,.2),.4*on)
        for k in range(4): mensch(c,150+k*250+t*95*(1+.1*k)-60,1790+(k%2)*50,250,k+1,ph=t*8+k,geh=True,last=('buendel','kiste')[k%2])
        funken(c,t,80,900,1700,520)
    elif i==4:
        for k,x in enumerate((-60,150,420)): qualm(c,x,1270,t+k*4,1.05-.12*k,14,1,seed=k+3)
        [flamme(c,20+k*82-40*p,1260-(k%2)*20,170-k*8,t+k,k,.4) for k in range(8)]; fluss(c,1440,t,(.90,.58,.38),(.20,.30,.36)); put(c,q.a,-20-60*p); [flamme(c,30+k*118-60*p,1225,110,t+k,k+9,.4) for k in range(4)]
        for k in range(8): glow(c,60+k*70,1500+k*20,90,(1,.6,.25),.35+.1*sin(t*6+k))
        kahn(c,900-90*p,1530,250,t,2,.25); kahn(c,170+110*p,1590,330,t,1,.1); kahn(c,640-70*p,1740,560,t,0); funken(c,t,40,900,1400,260)
    elif i==5:
        qualm(c,900,1400,t+4,1.2,16,-.5,seed=1); qualm(c,1080,1400,t+9,1.1,14,-.6,seed=7); put(c,q.b,-60-30*p); [flamme(c,620+k*95,1420-(k%2)*50,200+k*14,t+k,k,-.25) for k in range(6)]
        g=ease(t/3); [flamme(c,860+k*130,1200,300+190*g,t+k,k+8,-.25) for k in range(3)]; put(c,q.v,-60+20*p); [flamme(c,x+20*p,y,90+50*g,t+k,k+8,-.15) for k,(x,y) in enumerate(((910,1270),(1025,1275),(1045,1545)))]; glow(c,1000,1300,500,(1,.55,.2),.4)
        fall=max(0,min(1,(t-1.5)/1.1))**2; ang=-.03*min(1,t/1.5)-.02*sin(t*6)*(t<1.5)-.62*fall; c.save(); c.translate(330,1655); c.rotate(ang); put(c,q.h,-150,-1000); c.restore()
        if fall>0: [kreis(c,60+k*75,1650-70*sin(k*1.9)**2-60*min(1,(t-1.5)/2),80+50*min(1,(t-1.5)/1.5)*(1+.3*sin(k)),(.72,.60,.52),.75*max(0,1-(t-1.9)/3)) for k in range(7)]
        # Maenner mit Feuerhaken
        for k,x in enumerate((700,850,990)):
            Y=1800+(k%2)*35; mensch(c,x+30*min(1,t/2),Y,290,k*2,False,arm='zieh',dir=-1,ph=t*3)
            c.set_source_rgb(.62,.44,.26); c.set_line_width(11); X=x+30*min(1,t/2); hx,hy=(470+k*20,1170+k*70) if t<1.7 else (470+k*20-60*min(1,(t-1.7)*2),1170+k*70+230*min(1,(t-1.7)*2)); c.move_to(X+40,Y-215); c.line_to(hx,hy); c.stroke(); c.set_source_rgb(.55,.57,.62); c.set_line_width(12); c.arc(hx-14,hy+6,20,-.4*pi,.75*pi); c.stroke()
        funken(c,t,45,900,1600,-240)
    elif i==6:
        for k,x in enumerate((180,520,820)): qualm(c,x,1240,t+k*5,1.15,15,.45,(.16,.08,.15),(.66,.24,.14),k+1)
        z=1+.09*p; c.translate(540,1450); c.scale(z,z); c.translate(-540,-1450); [flamme(c,60+k*120,1310,230,t+k*2,k+3,.15) for k in range(9)]; put(c,q.a,-100); g=.55+.45*ease(t/3)
        [flamme(c,70+k*118,1235-(k%2)*8,210*g,t+k,k+30,.15) for k in range(9) if k not in(4,)]; flamme(c,540,965,190*g,t,77,.15); [flamme(c,30+k*150,1545,170,t+k*3,k+50,.12) for k in range(8)]; put(c,q.f,-60)
        for k in range(5): mensch(c,120+k*215,1860+(k%2)*30,235,k+2,dark=.80,arm='ab')
        funken(c,t,80,800,1650,110)
    elif i==7:
        X=(300,585,870); T=(.9,2.0,99); e=ease((t-2.6)/1.6); [qualm(c,-30+k*110,1400,t+k*4,.95,12,.7,seed=k,a=.85-.45*e) for k in range(2)]; put(c,q.b,-60); [flamme(c,-10+k*62,1470,200*(1-.75*e),t+k,k,.2) for k in range(4)]; put(c,q.g)
        for k in(2,1,0):
            u=t-T[k]
            if u<0: put(c,q.h[k],X[k]-250,1650-850)
            else:
                r=random.Random(k); f=max(0,1-u*2.2); glow(c,X[k],1450,600,(1,.88,.55),f); poly_col=(.33,.22,.2)
                for j in range(26):
                    a=r.uniform(-pi*.95,-pi*.05); v=r.uniform(420,980); x=X[k]+cos(a)*v*min(u,2.2); y=1500+sin(a)*v*u+760*u*u
                    if y<1690: c.save(); c.translate(x,y); c.rotate(u*r.uniform(-7,7)); rect(c,-34,-8,r.uniform(36,90),16,r.choice([BALK,HOLZ,PUTZ[1],(.5,.27,.21)])); c.restore()
                for j in range(12): m=min(1,u*2.5); kreis(c,X[k]+r.uniform(-150,150)*m,1600-r.uniform(0,330)*m,r.uniform(70,125)*m,mix((.55,.45,.45),(.80,.68,.60),r.random()),.85*max(0,1-u/2.4))
                c.set_source_rgb(.30,.23,.24); poly(c,[(X[k]-150,1665),(X[k]-95,1610),(X[k]-30,1590),(X[k]+20,1615),(X[k]+80,1585),(X[k]+150,1665)]); c.set_source_rgb(*HOLZ); c.set_line_width(14); [(c.move_to(X[k]-90+j*55,1660),c.line_to(X[k]-40+j*50,1560+j%2*30),c.stroke()) for j in range(4)]
        [mensch(c,x,1840,250,k+3,False,arm='hoch' if t>3 else 'ab',dir=(1,-1)[k%2],ph=t*4+k) for k,x in enumerate((190,470,760,960))]
    elif i==8:
        put(c,q.a,-60-110*p); [smoke(c,120+k*260,1420,t+k*3,(.42,.40,.45),.28,9,.5,50,k) for k in range(4)]; birds(c,t,6,1010,(.30,.30,.36),45)
        for k,x in enumerate((90,560,980)):
            X=x-60*p; c.set_source_rgb(*((.90,.84,.72),(.80,.70,.60),(.86,.80,.74))[k]); w=16*sin(t*1.5+k); poly(c,[(X-170,1680),(X,1500),(X+175+w*.4,1680)]); c.set_source_rgb(.36,.28,.27); poly(c,[(X-42,1680),(X,1545),(X+40+w,1680)]); c.set_source_rgb(.45,.33,.24); c.set_line_width(9); c.move_to(X,1680); c.line_to(X,1478); c.stroke()
        for k,x in enumerate((230,350,430,720,850)): mensch(c,x-90*p,1800+(k%2)*40,(255,240,160,260,245)[k],k+1,last=('buendel',None,None,'kiste',None)[k],ph=t+k)
        rect(c,545-90*p,1770,130,80,HOLZ); rect(c,545-90*p,1800,130,10,(.3,.18,.11)); kreis(c,610-90*p,1735,55,(.80,.72,.58),1,.75)
    elif i==9:
        for k,(x,y,s) in enumerate(((120,900,1),(760,860,1.2))): [kreis(c,x+d*s+t*8,y-e*s,r*s,(1,1,1),.75) for d,e,r in((0,0,36),(46,14,48),(100,4,38),(52,-8,42))]
        birds(c,t,6,980,(.25,.38,.5),50); put(c,q.a,-40-60*p); X=-40-60*p+830; n=ease(t/3.5); y=700-270*(.35+.65*n); c.save(); c.translate(X-180,960); c.rectangle(0,y,400,720-y); c.clip(); put(c,q.h); c.restore()
        c.set_source_rgb(.72,.54,.33); c.set_line_width(11); [ (c.move_to(X-165+k*110,1662),c.line_to(X-165+k*110,1290),c.stroke()) for k in range(4)]; [ (c.move_to(X-185,yy),c.line_to(X+185,yy),c.stroke()) for yy in(1540,1400)]
        mensch(c,X-90,1398,130,3,False,arm='hoch',ph=t); mensch(c,X+70,1538,130,6,False,arm='zieh',ph=t)
        for k in range(12): rect(c,470+(k%4)*46-60*p,1790-(k//4)*24,43,21,mix(ZIEGEL,(1,1,1),.05*(k%3)))
        mensch(c,170+110*p,1830,270,4,False,geh=True,ph=t*6,last='kiste'); mensch(c,345+80*p,1860,260,1,True,geh=True,ph=t*6); mensch(c,890-120*p,1850,275,5,False,geh=True,ph=t*6+1,dir=-1)
