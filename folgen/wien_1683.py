from art import *
NIGHT=(.09,.11,.22)
SCENES=[
dict(say=[("Du wachst in Wien auf.",1),("Es ist acht Uhr früh.",1,"Es ist 8 Uhr früh."),("Das Jahr: sechzehnhundertdreiundachtzig.",1,"Das Jahr 1683")],txt=["Du wachst in Wien auf.","Es ist 8 Uhr früh.","Das Jahr: 1683."],hl=2,booms=[1.9,3.7]),
dict(say=[("Seit sechzig Tagen ist deine Stadt belagert.",2,"Seit 60 Tagen ist deine Stadt belagert.")],txt=["Seit 60 Tagen ist","deine Stadt belagert."],hl=0,booms=[.7,2.3,3.6]),
dict(say=[("Vor den Mauern: rund hundertfünfzigtausend Mann des Osmanischen Reichs.",3,"Vor den Mauern rund 150.000 Mann des Osmanischen Reichs.")],txt=["Vor den Mauern:","rund 150.000 Mann","des Osmanischen Reichs."],hl=1,booms=[1.5,3.4],min=5),
dict(say=[("Drinnen: nur rund elftausend Soldaten.",2,"Drinnen nur rund 11.000 Soldaten."),("Dazu wüten Krankheiten.",1)],txt=["Drinnen: nur rund","11.000 Soldaten.","Dazu wüten Krankheiten."],hl=1,booms=[.9,2.6,4.3],min=5),
dict(say=[("Und der Kaiser?",1),("Längst geflohen.",1)],txt=["Und der Kaiser?","Längst geflohen."],hl=1,sfx=['hoofs']),
dict(say=[("Dann siehst du es:",1),("Am Kahlenberg bewegt sich etwas.",2)],txt=["Dann siehst du es:","Am Kahlenberg","bewegt sich etwas."],hl=1,booms=[3.2],min=4.6),
dict(say=[("König Sobjeski greift an.",1,"König Sobieski greift an."),("Tausende Reiter stürmen los.",2)],txt=["König Sobieski greift an.","Tausende Reiter","stürmen los."],hl=0,booms=[1.2,3.1],sfx=['hoofs'],hours=lambda t:8+ease(t/1.6)*8.5,min=5),
dict(say=[("Am Abend ist Wien frei.",2)],txt=["Am Abend","ist Wien frei."],hl=1,sfx=['bells'],hours=lambda t:16.5+ease(t/1.2)*2),
]
def city(col,win,seed,b,dx,dh,back=None):
    def f(c):
        if back: houses(c,-40,1400,b-40,90,190,seed+9,back)
        houses(c,-40,1400,b,80,190,seed,col,win,.3); c.set_source_rgb(*col)
        dom(c,dx,b,dh); tower(c,dx-330,b,62,300); tower(c,dx+520,b,54,330); c.rectangle(0,b-2,1400,900); c.fill()
    return L(1400,H,f)
def wall(col,b,edge):
    def f(c):
        c.set_source_rgb(*col); poly(c,[(-10,H),(-10,b+60),(260,b+60),(420,b),(760,b),(900,b+80),(1400,b+80),(1400,H)])
        c.set_source_rgba(*edge,.55); c.set_line_width(7); c.move_to(-10,b+60); [c.line_to(*p) for p in((260,b+60),(420,b),(760,b),(900,b+80),(1400,b+80))]; c.stroke()
        r=random.Random(4); c.set_line_width(3)
        for j in range(16):
            for k in range(14):
                y=b+130+j*48; x=k*110+(j%2)*55; c.set_source_rgba(*edge,r.uniform(.03,.14)); c.rectangle(x,y,102,40); c.fill()
    return L(1400,H,f)
def setup(i):
    q=leer(); c=q.c
    dawn=[(0,INK),(.35,mix(INK,RED,.4)),(.58,RED),(.72,AMB),(1,AMB)]
    if i==0:
        sky(c,W,H,dawn); glow(c,700,1350,700,(1,.8,.45),.8); q.a=city(INK,AMB,3,1560,660,620,mix(INK,RED,.5))
        def room(c):
            c.set_source_rgb(*mix(INK,(0,0,0),.35)); c.rectangle(0,0,1300,H); c.fill()
            c.set_operator(C.OPERATOR_CLEAR); c.rectangle(250,960,800,720); c.fill(); c.arc(650,960,400,pi,0); c.fill(); c.set_operator(C.OPERATOR_OVER)
            c.set_source_rgb(*mix(INK,AMB,.16)); c.rectangle(190,1680,920,46); c.fill()
            c.set_line_width(20); c.arc(650,960,404,pi,0); c.line_to(1054,1680); c.move_to(246,960); c.line_to(246,1680); c.stroke()
            c.set_line_width(14); c.move_to(650,560); c.line_to(650,1680); c.move_to(250,1200); c.line_to(1050,1200); c.stroke()
        q.f=L(1300,H,room)
    if i==1:
        sky(c,W,H,dawn); glow(c,300,1300,800,(1,.75,.4),.6); q.a=city(INK,AMB,12,1560,760,680,mix(INK,RED,.5)); q.f=wall(mix(INK,RED,.13),1600,AMB)
    if i==2:
        sky(c,W,H,[(0,INK),(.4,mix(INK,RED,.5)),(.6,AMB),(1,AMB)]); glow(c,800,1100,700,(1,.85,.55),.7)
        def rows(k):
            def f(c):
                r=random.Random(20+k); b=1130+k*150; s=60+k*62; col=mix(mix(AMB,RED,.7),INK,[.15,.45,.7,1][k])
                c.set_source_rgb(*col); c.rectangle(0,b,1700,H); c.fill(); x=-40
                while x<1700:
                    w=s*r.uniform(.9,1.5); h=s*r.uniform(.8,1.15); c.set_source_rgb(*mix(col,CREAM,r.uniform(0,.13)))
                    c.move_to(x,b+4); c.line_to(x+w*.06,b-h*.45); c.curve_to(x+w*.35,b-h*.65,x+w*.45,b-h*.9,x+w*.5,b-h*1.2); c.curve_to(x+w*.55,b-h*.9,x+w*.65,b-h*.65,x+w*.94,b-h*.45); c.line_to(x+w,b+4); c.fill()
                    c.set_source_rgb(*mix(col,(0,0,0),.35)); poly(c,[(x+w*.42,b+4),(x+w*.5,b-h*.42),(x+w*.58,b+4)])
                    c.set_source_rgb(*col); c.set_line_width(max(2,s*.025)); c.move_to(x+w*.5,b-h*1.15); c.line_to(x+w*.5,b-h*1.55); c.stroke()
                    c.set_source_rgb(*mix(RED,col,.4)); poly(c,[(x+w*.5,b-h*1.55),(x+w*.5+s*.35,b-h*1.46),(x+w*.5,b-h*1.37)])
                    x+=w*r.uniform(1.0,1.35)
            return f
        q.r=[L(1700,H,rows(k)) for k in range(4)]
    if i==3:
        sky(c,W,H,[(0,INK),(.45,mix(INK,RED,.55)),(.75,mix(RED,AMB,.5)),(1,AMB)]); glow(c,540,1300,650,AMB,.55); q.a=city(mix(INK,RED,.42),None,31,1500,250,520); q.f=wall(INK,1430,AMB)
    if i==4:
        sky(c,W,H,[(0,(.03,.045,.11)),(.6,NIGHT),(1,mix(NIGHT,(.3,.4,.6),.5))]); r=random.Random(2)
        for _ in range(130): glow(c,r.uniform(0,W),r.uniform(0,1300),r.uniform(2,6),CREAM,.8)
        glow(c,820,1010,330,CREAM,.35); c.set_source_rgb(*CREAM); c.arc(820,1010,78,0,2*pi); c.fill()
        def hill(c):
            c.set_source_rgb(*mix(NIGHT,(.3,.4,.6),.18)); c.move_to(0,1400); [c.line_to(x,1400-70*sin(x/310)-25*sin(x/120)) for x in range(0,1500,10)]; c.line_to(1500,H); c.line_to(0,H); c.fill()
        q.a=L(1500,H,hill)
        def tr(c):
            r=random.Random(6); c.set_source_rgb(*INK); c.rectangle(0,1640,2000,400); c.fill()
            for k in range(16):
                x=k*130+r.uniform(-30,30); h=r.uniform(90,210)
                for j in range(3): poly(c,[(x-h*.3+j*h*.05,1645-h*.28*j),(x,1645-h*.28*j-h*.5),(x+h*.3-j*h*.05,1645-h*.28*j)])
        q.f=L(2000,H,tr)
    if i==5:
        sky(c,W,H,[(0,mix(INK,(.2,.35,.55),.3)),(.4,mix(RED,INK,.35)),(.62,AMB),(1,CREAM)]); glow(c,760,1040,620,(1,.9,.65),.9)
        q.y=lambda x:1130-190*math.exp(-((x-420)/260)**2)-130*math.exp(-((x-960)/220)**2)+x*.03
        def hl(c):
            g=C.LinearGradient(0,900,0,1700); g.add_color_stop_rgb(0,*mix(INK,RED,.45)); g.add_color_stop_rgb(1,*mix(INK,RED,.12)); c.set_source(g)
            c.move_to(0,H); [c.line_to(x,q.y(x)) for x in range(0,1210,6)]; c.line_to(1210,H); c.fill()
            r=random.Random(3); c.set_source_rgb(*mix(INK,RED,.4))
            for _ in range(130):
                x=r.uniform(0,1200); y=q.y(x)+4; h=r.uniform(16,40); poly(c,[(x-h*.28,y),(x,y-h),(x+h*.28,y)])
        q.a=L(1210,H,hl); q.f=city(INK,AMB,44,1810,170,300)
        r=random.Random(8); q.p=[(r.uniform(20,1150),r.random(),r.uniform(-1,1),r.random()<.12) for _ in range(650)]
    if i==6:
        sky(c,W,H,[(0,mix(INK,RED,.2)),(.4,RED),(.65,AMB),(1,AMB)]); glow(c,820,1150,700,(1,.85,.5),.8)
    if i==7:
        sky(c,W,H,[(0,(.16,.17,.34)),(.35,(.6,.32,.38)),(.62,AMB),(.8,(1,.85,.6)),(1,CREAM)]); glow(c,360,1330,620,(1,.93,.7),1); q.a=city((.27,.19,.31),(1,.8,.4),12,1600,700,720,(.45,.27,.33))
    return q
def draw(q,i,t,p,c,F):
    if i==0:
        if F: glow(c,300,1450,600,(1,.95,.8),F*.9)
        put(c,q.a,-130-60*p); smoke(c,260,1420,t+5,(.2,.12,.15),.35,10,.7)
        z=1.0+.10*p*p; c.save(); c.translate(540,1300); c.scale(z,z); c.translate(-650,-1300); put(c,q.f)
        o=ease((t-.15)/1.3)
        for sd in(-1,1):
            c.save(); c.translate(650+sd*400,0); w=400*(1-o*1.55) if o<.645 else -400*(o-.645)*1.0
            c.scale(-sd*w/400 if abs(w)>1 else .003,1); c.set_source_rgb(*mix(INK,AMB,.13+.1*o)); c.rectangle(0,556,400,1124); c.fill()
            c.set_source_rgb(*mix(INK,AMB,.06)); [(c.rectangle(k*80,556,5,1124),c.fill()) for k in range(1,5)]; c.rectangle(0,760,400,26); c.rectangle(0,1500,400,26); c.fill(); c.restore()
        c.restore()
    elif i==1:
        if F: glow(c,850,1430,800,(1,.95,.8),F)
        put(c,q.a,-120-90*p); smoke(c,240,1450,t+9,(.16,.1,.14),.5,16,1); smoke(c,840,1500,t+3,(.16,.1,.14),.45,14,.8,seed=2); put(c,q.f,-60-190*p)
        for k,x in enumerate((190,470,640,950)): c.set_source_rgb(*mix(INK,RED,.13)); soldier(c,x+190-190*p-60,1664 if x<300 else(1602 if x<760 else 1682),74)
    elif i==2:
        for k in range(4): put(c,q.r[k],-40-(50+k*110)*p); 
        for k,(x,y) in enumerate(((260,1290),(820,1440),(430,1590))):
            X=x-(100+k*110)*p; glow(c,X,y,130,AMB,.6+.15*sin(t*13+k)); smoke(c,X,y,t+k*4,(.25,.13,.14),.25,8,.5,30,k)
        if F: glow(c,760,1180,900,(1,.95,.8),F*.8)
    elif i==3:
        if F: glow(c,800,1300,900,(1,.93,.75),F)
        put(c,q.a,-60-50*p); smoke(c,860,1470,t+6,(.2,.11,.13),.55,18,1.1,-50); put(c,q.f,-90-70*p); X=70-70*p
        c.set_source_rgb(*INK)
        for x,s,l in((330,190,0),(470,200,.05),(610,185,-.04)): soldier(c,x-20+X,1436,s,True,l+.015*sin(t*2+x))
        c.save(); c.translate(790+X,1510); c.rotate(-pi/2+.12); soldier(c,0,0,170,False); c.restore()
        if t>2.6: pass
    elif i==4:
        put(c,q.a,-120*p); x=235+110*p; g=1640; c.set_source_rgb(*mix(INK,(0,0,0),.2)); b=6*sin(t*9)
        c.save(); c.translate(x,b)
        c.move_to(-170,1590); c.curve_to(-190,1400,-150,1370,-120,1365); c.line_to(80,1365); c.curve_to(110,1370,140,1420,120,1500); c.curve_to(120,1560,70,1595,20,1595); c.fill()
        c.set_line_width(16); c.move_to(-210,1585); c.line_to(210,1575); c.line_to(450,1535); c.stroke()
        c.set_source_rgb(*AMB); c.rectangle(-110,1410,75,80); c.rectangle(0,1410,70,80); c.fill(); glow(c,-20,1450,210,AMB,.35)
        c.set_source_rgb(*mix(INK,(0,0,0),.2)); soldier(c,155,1580,130,False,.1); c.restore()
        for wx,r in((-150,72),(130,58)):
            c.set_line_width(11); c.arc(x+wx,g-r+6,r,0,2*pi); c.stroke(); c.set_line_width(6)
            for k in range(8): a=k*pi/4+t*6; c.move_to(x+wx,g-r+6); c.line_to(x+wx+cos(a)*r,g-r+6+sin(a)*r)
            c.stroke()
        horse(c,x+370,g,155,t*13); horse(c,x+570,g,155,t*13+1.2); put(c,q.f,-900*p)
    elif i==5:
        put(c,q.a,-60*p)
        for x,u,v,fg in q.p:
            k=p*1.15-u*.85+.12
            if k<0: continue
            k=min(k,1); X=x+v*60*k-60*p; y=q.y(max(0,min(1200,x+v*60*k)))+k*430; s=5+k*9
            c.set_source_rgb(*mix(AMB,CREAM,.35+.3*v)); c.rectangle(X,y-s*1.6,s*.7,s*1.6); c.fill()
            if fg: c.set_source_rgb(*CREAM); c.rectangle(X,y-s*5,1.8,s*4); c.fill(); c.set_source_rgb(*RED); poly(c,[(X,y-s*5),(X+s*2.2,y-s*4.3+2*sin(t*9+x)),(X,y-s*3.6)])
        if F: glow(c,860,1330,500,(1,.95,.8),F*.8)
        put(c,q.f,-30-60*p)
    elif i==6:
        if F: glow(c,900,1200,900,(1,.95,.8),F*.7)
        ground(c,1290,mix(RED,INK,.35),t,260); c.set_source_rgb(*mix(RED,INK,.4))
        for k in range(8): c.set_source_rgb(*mix(RED,INK,.45)); horse(c,-150+k*165+70*p*2,1310,78,t*14+k*1.7,True,True,mix(RED,INK,.2))
        ground(c,1450,mix(RED,INK,.7),t,520)
        for k in range(5): c.set_source_rgb(*mix(RED,INK,.75)); horse(c,-170+k*280+110*p*2,1475,150,t*14+k*2.3,True,True,RED,k%2==0)
        for k in range(9): glow(c,(k*170-t*420)%1400-150,1500,170,mix(AMB,RED,.4),.3)
        ground(c,1690,INK,t,900)
        for k in range(2): c.set_source_rgb(*INK); horse(c,140+k*540+90*p,1735,270,t*14+k*2,True,True,RED,True)
        for k in range(7): glow(c,(k*230-t*800)%1600-200,1800,210,mix(AMB,INK,.35),.35)
    elif i==7:
        put(c,q.a,-110-50*p); X=700-110-50*p
        c.set_source_rgb(*INK)
        for k in range(16):
            x=(k*97+t*(60+k%5*9))%1700-80; y=1010+130*sin(k*2.1)+25*sin(t*.9+k); w=17+5*(k%3); f=sin(t*11+k*1.3)*w*.6
            c.set_line_width(4.5); c.move_to(x-w,y-f); c.curve_to(x-w*.4,y-w*.35,x,y,x,y); c.curve_to(x,y,x+w*.4,y-w*.35,x+w,y-f); c.stroke()
        for k,x in enumerate((130,330,520,760,930)):
            up=abs(sin(t*5+k*1.4)); c.set_source_rgb(*mix(INK,(0,0,0),.3)); y=1830-16*up; soldier(c,x,y,190,False,.05*sin(t*4+k))
            c.set_line_width(17); c.set_line_cap(C.LINE_CAP_ROUND)
            for sd in(-1,1): c.move_to(x+sd*20,y-165); c.line_to(x+sd*(62+10*up),y-275-25*up); c.stroke()
        ground(c,1822,mix(INK,(0,0,0),.3),0,0)
