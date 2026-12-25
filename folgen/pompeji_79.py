from art import *
SKYM=[(0,(.16,.27,.45)),(.4,(.55,.5,.55)),(.62,AMB),(.8,(1,.85,.62)),(1,CREAM)]
DARK=(.10,.085,.11); ASH=(.30,.26,.27); LAVA=(1,.42,.12); ROOF=(.55,.23,.15); WALLC=(.80,.62,.42)
spin=lambda a,b:(lambda t:a+(b-a)*ease(t/1.6))
SCENES=[
dict(say=[("Du wachst in Pompeji auf.",1),("Es ist acht Uhr früh.",1,"Es ist 8 Uhr früh."),("Das Jahr: neunundsiebzig nach Christus.",1,"Das Jahr 79 nach Christus.")],txt=["Du wachst in Pompeji auf.","Es ist 8 Uhr früh.","Das Jahr: 79 n. Chr."],hl=2,min=6),
dict(say=[("Die Bäckereien öffnen.",1),("Ein Morgen wie jeder andere.",2)],txt=["Die Bäckereien öffnen.","Ein Morgen","wie jeder andere."],hl=0,sfx=['steps']),
dict(say=[("Nur die Erde bebt seit Tagen.",2),("Aber das kennt man hier.",1)],txt=["Nur die Erde","bebt seit Tagen.","Aber das kennt man hier."],hl=1,sfx=['rumble']),
dict(say=[("Rund elftausend Menschen leben im Schatten des Vesuvs.",3,"Rund 11.000 Menschen leben im Schatten des Vesuvs.")],txt=["Rund 11.000 Menschen","leben im Schatten","des Vesuvs."],hl=0,min=4.5),
dict(say=[("Gegen ein Uhr mittags",1),("explodiert der Berg.",1)],txt=["Gegen 1 Uhr mittags","explodiert der Berg."],hl=1,booms=[1.9,2.5,3.4],hours=spin(8,13),sfx=['rumble'],min=5),
dict(say=[("Die Wolke steigt über dreißig Kilometer hoch.",2,"Die Wolke steigt über 30 Kilometer hoch.")],txt=["Die Wolke steigt","über 30 Kilometer hoch."],hl=1,hours=13.5,booms=[2.6],sfx=['rumble','wind'],min=4.6),
dict(say=[("Stundenlang regnet es Steine.",2),("Dächer stürzen ein.",1)],txt=["Stundenlang","regnet es Steine.","Dächer stürzen ein."],hl=1,hours=spin(13.5,18),booms=[2.9],sfx=['rain','rumble'],min=5),
dict(say=[("Viele fliehen.",1),("Andere verstecken sich in ihren Häusern.",2)],txt=["Viele fliehen.","Andere verstecken sich","in ihren Häusern."],hl=0,hours=spin(18,20),sfx=['steps','rain']),
dict(say=[("Am nächsten Morgen",1),("ist Pompeji verschwunden.",1)],txt=["Am nächsten Morgen","ist Pompeji verschwunden."],hl=1,hours=spin(20,32),sfx=['wind'],min=5.2),
]
def vesuv(c,b,h,col,x=600,snow=None):
    c.set_source_rgb(*col); c.move_to(x-900,b)
    c.curve_to(x-420,b-h*.12,x-230,b-h*.62,x-95,b-h*.97); c.curve_to(x-50,b-h*1.02,x-20,b-h*.95,x,b-h*.96); c.curve_to(x+40,b-h*.98,x+70,b-h*1.01,x+105,b-h*.94)
    c.curve_to(x+260,b-h*.55,x+470,b-h*.15,x+980,b); c.line_to(x+980,H); c.line_to(x-900,H); c.fill()
def villen(c,x0,x1,b,s,seed,wall,roof,win=None):
    "Roemische Haeuser: flache Ziegeldaecher, Saeulengaenge"
    r=random.Random(seed); x=x0
    while x<x1:
        w=s*r.uniform(1.0,2.1); h=s*r.uniform(.6,1.15); co=mix(wall,(0,0,0),r.uniform(0,.16)); c.set_source_rgb(*co); c.rectangle(x,b-h,w,h+4); c.fill()
        c.set_source_rgb(*mix(roof,(0,0,0),r.uniform(0,.15))); poly(c,[(x-s*.08,b-h+1),(x+w*.12,b-h-s*.26),(x+w*.88,b-h-s*.26),(x+w+s*.08,b-h+1)])
        if r.random()<.45 and s>60:
            c.set_source_rgb(*mix(co,(0,0,0),.4)); c.rectangle(x+w*.08,b-h*.72,w*.84,h*.72); c.fill(); c.set_source_rgb(*mix(co,CREAM,.25)); n=max(3,int(w/(s*.32)))
            for k in range(n+1): c.rectangle(x+w*.08+k*w*.80/n,b-h*.72,s*.07,h*.72); c.fill()
        else:
            for k in range(int(w/(s*.42))):
                lit=win and r.random()<.5; c.set_source_rgb(*(win if lit else mix(co,(0,0,0),.5))); c.rectangle(x+s*.18+k*s*.42,b-h*.68,s*.13,s*.2); c.fill()
        x+=w+r.choice((0,0,s*.12))
def tempel(c,x,b,s,col):
    c.set_source_rgb(*col); c.rectangle(x-s*.62,b-s*.1,s*1.24,s*.1); c.fill(); c.rectangle(x-s*.55,b-s*.75,s*1.1,s*.1); c.fill(); poly(c,[(x-s*.6,b-s*.75),(x,b-s*1.05),(x+s*.6,b-s*.75)])
    for k in range(6): c.rectangle(x-s*.5+k*s*.184,b-s*.68,s*.08,s*.6); c.fill()
def wolke(c,x,y,r,t,n,col,hot=None,seed=1,a=.9):
    "brodelnde Aschewolke aus Ballen"
    g=random.Random(seed)
    B=[(g.uniform(-1,1),g.uniform(-1,1),g.uniform(.28,.5),g.random()*6) for _ in range(n)]; B.sort(key=lambda b:b[1])
    for u,v,q,f in B:
        X=x+u*r+sin(t*.8+f)*r*.04; Y=y+v*r*.5+cos(t*.7+f)*r*.04; k=q*r
        gr=C.RadialGradient(X-k*.3,Y-k*.35,0,X,Y,k); hi=mix(col,hot,.55) if hot and v>.25 else mix(col,CREAM,.16)
        gr.add_color_stop_rgba(0,*hi,a); gr.add_color_stop_rgba(.75,*mix(col,(0,0,0),.18),a); gr.add_color_stop_rgba(1,*mix(col,(0,0,0),.3),0); c.set_source(gr); c.arc(X,Y,k,0,2*pi); c.fill()
def saeule(c,x,y0,y1,w0,w1,t,col,hot):
    n=34
    for k in range(n):
        p=((k/n+t*.12)%1); y=y0+(y1-y0)*p; w=w0+(w1-w0)*p**1.6; X=x+sin(k*2.4+t)*w*.35
        g=C.RadialGradient(X-w*.2,y-w*.2,0,X,y,w); a=min(1,p*8)*.85; m=mix(hot,col,min(1,p*2.6)); g.add_color_stop_rgba(0,*mix(m,CREAM,.12),a); g.add_color_stop_rgba(.7,*mix(m,(0,0,0),.15),a); g.add_color_stop_rgba(1,*m,0); c.set_source(g); c.arc(X,y,w,0,2*pi); c.fill()
def steine(c,t,n,sp,col,smin=4,smax=13,seed=3):
    g=random.Random(seed)
    for _ in range(n):
        x=g.uniform(-50,W+250); v=g.uniform(.75,1.25)*sp; y=(g.uniform(0,H)+t*v)%(H+60)-30; s=g.uniform(smin,smax); c.set_source_rgba(*mix(col,CREAM,g.uniform(0,.25)),.95)
        X=x-y*.12; c.move_to(X-s,y); c.line_to(X-s*.3,y-s); c.line_to(X+s,y-s*.4); c.line_to(X+s*.6,y+s*.8); c.close_path(); c.fill()
def setup(i):
    q=leer(); c=q.c
    if i==0:
        sky(c,W,H,SKYM); glow(c,820,1180,620,(1,.95,.75),.9); vesuv(c,1500,470,(.36,.36,.47),470)
        q.a=L(1400,H,lambda c:villen(c,-20,1400,1660,110,4,WALLC,ROOF))
        def room(c):
            c.set_source_rgb(.46,.13,.10); c.paint(); c.set_source_rgb(.30,.08,.075); c.rectangle(0,1700,1300,300); c.fill()
            c.set_source_rgb(*mix(AMB,RED,.25)); [(c.rectangle(0,y,1300,h),c.fill()) for y,h in((1700,12),(1722,5),(840,8))]
            for x in(70,1190): c.set_source_rgb(*mix(AMB,CREAM,.3)); c.set_line_width(5); c.rectangle(x-34,960,74,620); c.stroke()
            c.set_operator(C.OPERATOR_CLEAR); c.rectangle(300,900,700,760); c.fill(); c.set_operator(C.OPERATOR_OVER)
            c.set_source_rgb(*mix(CREAM,ROOF,.25)); c.rectangle(250,1655,800,48); c.fill(); c.rectangle(250,858,800,46); c.fill()
            for x in(262,962): c.rectangle(x,900,76,760); c.fill(); c.set_source_rgb(*mix(CREAM,ROOF,.45)); [(c.rectangle(x+12+k*20,915,6,730),c.fill()) for k in range(3)]; c.set_source_rgb(*mix(CREAM,ROOF,.25))
        q.f=L(1300,H,room)
    if i==1:
        sky(c,W,H,SKYM); vesuv(c,1360,330,(.42,.41,.5),760); q.a=L(1400,H,lambda c:(villen(c,-20,1400,1430,130,9,mix(WALLC,CREAM,.2),ROOF)))
        def shop(c):
            c.set_source_rgb(*mix(WALLC,ROOF,.25)); c.rectangle(0,1130,760,660); c.fill(); c.set_source_rgb(*ROOF); poly(c,[(-10,1135),(-10,1040),(770,1080),(800,1140)])
            c.set_source_rgb(.17,.09,.08); c.rectangle(80,1250,560,540); c.fill()
            c.set_source_rgb(.42,.24,.18); c.move_to(400,1600); c.arc(500,1500,110,pi,0); c.line_to(610,1600); c.fill(); c.set_source_rgb(*AMB); c.move_to(450,1560); c.arc(500,1520,50,pi,0); c.line_to(550,1560); c.fill()
            c.set_source_rgb(*mix(CREAM,ROOF,.2)); c.rectangle(50,1600,620,34); c.fill(); c.set_source_rgb(*mix(WALLC,ROOF,.5)); c.rectangle(70,1634,580,160); c.fill()
            for k in range(6):
                x=120+k*92; c.set_source_rgb(.72,.42,.16); c.save(); c.translate(x,1590); c.scale(1,.55); c.arc(0,0,40,pi,2*pi); c.restore(); c.fill(); c.set_source_rgb(.5,.27,.1); c.set_line_width(3)
                for d in(-18,0,18): c.move_to(x,1570); c.line_to(x+d,1589); c.stroke()
        q.f=L(900,H,shop)
    if i==2:
        sky(c,W,H,SKYM); glow(c,300,1150,500,(1,.93,.7),.7); vesuv(c,1500,560,(.35,.35,.45),620); q.a=L(1400,H,lambda c:villen(c,-20,1400,1620,120,14,WALLC,ROOF)); 
        def tisch(c):
            c.set_source_rgb(.23,.12,.10); c.rectangle(-60,1690,1300,300); c.fill()
            for x,s in((250,1),(560,1.35),(850,.9)):
                c.set_source_rgb(.62,.28,.16); c.move_to(x-26*s,1692); c.curve_to(x-105*s,1590,x-85*s,1500,x-30*s,1480-60*s+40); c.line_to(x-34*s,1450-50*s+30); c.line_to(x+34*s,1450-50*s+30); c.line_to(x+30*s,1480-60*s+40); c.curve_to(x+85*s,1500,x+105*s,1590,x+26*s,1692); c.fill()
                c.set_source_rgb(.23,.12,.10); c.rectangle(x-78*s,1560,156*s,12); c.fill()
        q.f=L(1200,H,tisch)
    if i==3:
        sky(c,W,H,SKYM); glow(c,200,1100,600,(1,.93,.7),.8); vesuv(c,1420,640,(.38,.37,.47),560); fl=lambda c,y,co:(c.set_source_rgb(*co),c.rectangle(0,y,1700,H),c.fill()); q.a=L(1400,H,lambda c:(fl(c,1476,(.58,.44,.33)),villen(c,-20,1400,1480,70,21,mix(WALLC,CREAM,.25),mix(ROOF,AMB,.2))))
        q.b=L(1500,H,lambda c:(fl(c,1636,(.45,.31,.25)),villen(c,-20,1500,1640,110,22,WALLC,ROOF),tempel(c,820,1600,330,mix(CREAM,WALLC,.3)))); q.f=L(1600,H,lambda c:villen(c,-20,1600,1960,190,23,mix(WALLC,ROOF,.45),mix(ROOF,(0,0,0),.25)))
    if i in(4,5):
        sky(c,W,H,[(0,(.20,.20,.28)),(.4,(.5,.33,.31)),(.65,mix(AMB,RED,.35)),(1,AMB)]); q.v=L(W,H,lambda c:vesuv(c,1560,560 if i==4 else 300,(.20,.17,.23),560)); q.a=L(1400,H,lambda c:villen(c,-20,1400,1700 if i==4 else 1760,115 if i==4 else 56,31,(.36,.24,.22),(.26,.12,.12),None))
    if i in(6,7):
        sky(c,W,H,[(0,DARK),(.5,(.2,.13,.14)),(.75,(.42,.18,.12)),(1,(.55,.24,.12))]); vesuv(c,1420,330,(.12,.09,.12),700); glow(c,700,1080,330,LAVA,.6)
        q.a=L(1500,H,lambda c:villen(c,-20,1500,1560,130,41,(.27,.19,.19),(.19,.11,.12),AMB))
    if i==8:
        sky(c,W,H,[(0,(.33,.33,.37)),(.5,(.58,.54,.53)),(.7,(.80,.72,.64)),(1,(.7,.65,.6))]); glow(c,260,1140,420,CREAM,.8)
        c.set_source_rgb(.45,.43,.45); c.move_to(-50,1480); c.curve_to(250,1420,360,1230,450,1130); c.curve_to(510,1190,560,1185,620,1135); c.curve_to(720,1260,860,1420,1200,1480); c.fill()
        def f(c):
            c.set_source_rgb(.62,.58,.56); villen(c,150,1300,1640,120,41,(.40,.36,.36),(.36,.32,.33))
        q.a=L(1400,H,f)
    return q
def draw(q,i,t,p,c,F):
    if i==0:
        put(c,q.a,-120-50*p); birds(c,t,7,1130,(.25,.22,.3),45); z=1+.1*p*p; c.translate(540,1300); c.scale(z,z); c.translate(-650,-1300)
        o=ease((t-.15)/1.4); put(c,q.f)
        for d in(-1,1):   # Vorhang
            w=350*(1-o*.72); c.set_source_rgb(*mix(CREAM,AMB,.35)); x=650+d*350; c.move_to(x,900); c.line_to(x-d*w,900); c.curve_to(x-d*w*.9,1200,x-d*w*(1-.35*o),1400,x-d*w*.8,1655); c.line_to(x,1655); c.fill()
            c.set_source_rgba(*mix(AMB,ROOF,.5),.5); c.set_line_width(4); [(c.move_to(x-d*w*k/5,902),c.line_to(x-d*w*k/5*.85,1650),c.stroke()) for k in range(1,5)]
    elif i==1:
        put(c,q.a,-60-60*p); c.set_source_rgb(.60,.50,.40); c.rectangle(0,1428,W,600); c.fill()
        c.set_source_rgba(.3,.22,.2,.35); c.set_line_width(5)
        for k in range(8): y=1470+k*k*8+k*16; c.move_to(0,y); c.line_to(W,y); c.stroke()
        c.set_source_rgb(.36,.24,.24); [person(c,560+k*150-40*t*(1 if k%2 else -1),1560+k*14,170,t*5+k,False,True,k==1,1 if k%2==0 else -1) for k in range(4)]
        put(c,q.f,-30-20*p); smoke(c,470,1080,t+5,(.75,.7,.68),.4,10,.6,40); c.set_source_rgb(.20,.11,.12); c.save(); c.rectangle(0,1100,W,488); c.clip(); person(c,205,1690,300,0); c.restore(); person(c,790+60*sin(t*.4),1850,300,sin(t*4)*.6,False,True,True,-1)
    elif i==2:
        a=max(0,sin(t*1.5-.4))**.5*9; c.translate(sin(t*61)*a,cos(t*53)*a*.7); put(c,q.a,-90-40*p,0); birds(c,t*2.4,16,1050,(.2,.18,.26),90)
        put(c,q.f,-50+sin(t*71)*a*.6,0)
        for k in range(26):
            u=(t*.8+k*.137)%1; c.set_source_rgba(.45,.33,.28,.8*(1-u)*min(1,a/5)); c.arc((k*173)%W,1230+u*520,4+k%4,0,2*pi); c.fill()
    elif i==3:
        put(c,q.a,-40-40*p); put(c,q.b,-60-90*p); put(c,q.f,-80-190*p); birds(c,t,9,1020,(.3,.27,.35))
        for k in range(5): smoke(c,120+k*230-90*p,1500+k%2*60,t+k*3,(.85,.8,.78),.25,7,.35,20,k)
    elif i==4:
        g=max(0,t-1.9); a=min(9,g*30)*math.exp(-g*.4); c.translate(sin(t*67)*a,cos(t*59)*a)
        if g>0:
            glow(c,560,1010,700,LAVA,min(.8,g)); saeule(c,560,1040,1040-min(900,g*520),46,60+min(210,g*110),t*1.6,ASH,LAVA)
            if g>1.0: wolke(c,560,360+150*max(0,1.6-g),min(620,g*250),t,34,ASH,LAVA,2,min(.9,(g-1)*1.5))
        put(c,q.v)
        if g>0:
            glow(c,560,1010,170,(1,.8,.4),min(1,g*2)); r=random.Random(5)
            for k in range(26):
                vx=r.uniform(-330,330); vy=r.uniform(500,1000); u=(g-r.random()*.8)%1.9
                if g>.1 and u<g: x=560+vx*u; y=1000-vy*u+430*u*u; c.set_source_rgb(*LAVA); c.arc(x,y,r.uniform(4,10),0,2*pi); c.fill(); c.set_line_width(3); c.set_source_rgba(*AMB,.5); c.move_to(x,y); c.line_to(x-vx*.06,y+vy*.06-52*u); c.stroke()
        put(c,q.a,-90-20*p); c.set_source_rgb(.13,.08,.09); c.rectangle(0,1698,W,300); c.fill(); [person(c,170+k*190,1722+(k%2)*14,190,0,False,True,False,1 if k<3 else -1) for k in range(5)]
    elif i==5:
        glow(c,560,1270,420,LAVA,.7); saeule(c,560,1290,930,30,95,t*1.4,ASH,LAVA); wolke(c,560,860,560+90*p,t,46,ASH,LAVA,7,.92); wolke(c,560,800,380+60*p,t+3,26,mix(ASH,CREAM,.08),None,8,.9); put(c,q.v); glow(c,560,1270,110,(1,.8,.4),1)
        r=random.Random(int(t*7)); 
        if r.random()<.35 or F>.3:
            c.set_source_rgba(1,.95,.85,.9); c.set_line_width(5); x,y=r.uniform(300,800),760; c.move_to(x,y)
            for _ in range(7): x+=r.uniform(-45,45); y+=r.uniform(25,50); c.line_to(x,y)
            c.stroke()
        put(c,q.a,-60-30*p); c.set_source_rgb(.13,.08,.09); c.rectangle(0,1758,W,300); c.fill()
    elif i==6:
        put(c,q.a,-80-30*p); steine(c,t,150,900,(.42,.36,.36),3,7,9); c.set_source_rgb(.24,.20,.21); c.move_to(0,H); [c.line_to(x,1600-60*p+12*sin(x/50)) for x in range(0,1100,20)]; c.line_to(W,H); c.fill()
        c.set_source_rgb(.16,.11,.12); c.rectangle(120,1420,840,520); c.fill(); g=max(0,t-2.9); fall=min(1,g*1.7)**2
        c.set_source_rgb(.08,.05,.06); c.rectangle(430,1580,220,360); c.fill(); glow(c,540,1760,200,AMB,.45*(1-.6*fall)); c.set_source_rgb(.33,.15,.12)
        if g<=0: s=6*sin(t*2)+p*14; poly(c,[(70,1425),(230,1270),(540,1262+s),(850,1270),(1010,1425),(540,1425+s*.6)])
        else:
            poly(c,[(70,1425),(230,1270),(470,1330+170*fall),(500,1450+190*fall)]); poly(c,[(1010,1425),(850,1270),(610,1340+150*fall),(570,1460+180*fall)])
            for k in range(9): glow(c,540+(k-4)*60*(1+g),1440-60*g+30*(k%3),110+90*g,(.45,.38,.36),.5*math.exp(-g*.8))
        steine(c,t,90,1500,(.55,.48,.47),7,17,4)
    elif i==7:
        put(c,q.a,-60-60*p); c.set_source_rgb(.19,.14,.15); c.rectangle(0,1555,W,500); c.fill(); steine(c,t,110,900,(.42,.36,.36),3,7,9)
        for k in range(6): c.set_source_rgb(.11,.075,.085); person(c,-120+k*175+110*t*.6,1690+(k%2)*20,200,t*10+k*1.9,True,True,k%3==1)
        for k in range(3):
            x=-100+k*400+120*t; c.set_source_rgb(.055,.035,.045); person(c,x,1880,330,t*9.5+k*2.2,True); c.set_line_width(12); c.move_to(x+50,1660); c.line_to(x+118,1560); c.stroke(); glow(c,x+120,1530,190,AMB,.5+.1*sin(t*17+k)); glow(c,x+120,1535,40,(1,.9,.6),1)
        steine(c,t,60,1500,(.55,.48,.47),7,15,4)
    elif i==8:
        put(c,q.a,-80-40*p); y=1490; c.set_source_rgb(.60,.565,.55); c.move_to(0,H); [c.line_to(x,y+26*sin(x/190+1)+10*sin(x/67)) for x in range(0,1092,12)]; c.line_to(W,H); c.fill()
        c.set_source_rgb(.52,.485,.48); c.move_to(0,H); [c.line_to(x,1680+30*sin(x/230+3)+9*sin(x/80)) for x in range(0,1092,12)]; c.line_to(W,H); c.fill()
        c.set_source_rgb(.33,.30,.31)
        for x,h in((640,150),(720,95),(800,170)): c.rectangle(x-14,1730-h,28,h); c.fill(); c.rectangle(x-22,1730-h,44,14); c.fill()
        c.set_source_rgb(.52,.485,.48); c.rectangle(600,1722,250,30); c.fill(); r=random.Random(2)
        for k in range(110): x=(r.uniform(0,W)+22*sin(t*.7+k)+t*14)%W; yy=(r.uniform(0,H)+t*r.uniform(40,95))%H; c.set_source_rgba(.93,.90,.87,.75); c.arc(x,yy,r.uniform(2,6),0,2*pi); c.fill()
