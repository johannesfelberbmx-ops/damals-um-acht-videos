"""Damals um Acht: rendert eine Folge.  python3 kit/engine.py folgen/NAME.py stills|all
stills: nur Kontaktbogen (ohne Stimme). all: Stimme, Bild, Ton, fertige Datei videos/NAME.mp4"""
import sys,os,json,re,difflib,subprocess,importlib.util,math
K=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(K); sys.path.insert(0,K)
from art import *
import numpy as np
TTS=os.environ.get('DUA_TTS',os.path.expanduser('~/dua-tts')); FPS=30; R=44100
def load(p):
    s=importlib.util.spec_from_file_location('folge',p); m=importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
OUTRO=dict(say=[("Damals um Acht.",1),("In welchem Jahr wachst du morgen auf?",2)],txt=['','',''],min=4,outro=True,chord=(65.4,130.8,196,329.6,523.3))
CH=[(55,110,164.8,220),(55,110,174.6,220),(58.3,116.5,174.6,233.1),(55,110,164.8,261.6),(49,98,146.8,233.1),(58.3,146.8,174.6,293.7)]
def shade(c):
    g=C.LinearGradient(0,0,0,900); g.add_color_stop_rgba(0,*INK,.6); g.add_color_stop_rgba(.7,*INK,.35); g.add_color_stop_rgba(1,*INK,0); c.set_source(g); c.rectangle(0,0,W,900); c.fill()
class Film:
    def __init__(s,path):
        s.m=load(path); s.name=os.path.splitext(os.path.basename(path))[0]; s.w=os.path.join('/tmp/dua',s.name); os.makedirs(s.w,exist_ok=True)
        s.sc=s.m.SCENES+[OUTRO]; s.n=len(s.sc); c=surf(9,9)[1]
        for x in s.sc:
            if x['txt'][0]:
                assert len(x['txt'])<=3 and sum(n for _,n,*__ in x['say'])==len(x['txt']),('Zeilen passen nicht',x['txt'])
                font(c,100); x['size']=min(90,*(93000/c.text_extents(q)[2] for q in x['txt']))
                assert x['size']>=66,('Zeile zu lang, umbrechen',x['txt'])
        f=s.w+'/time.json'
        if os.path.exists(f): s.J=json.load(open(f))
        else: s.J=dict(DUR=[max(5,x.get('min',4)) for x in s.sc],LS=[[.4+.9*k for k in range(3)] for _ in s.sc],clips=[])
        if len(s.J['DUR'])!=s.n: os.remove(f); s.__init__(path)
    def voice(s):
        import sherpa_onnx as SO
        m=TTS+'/sherpa-onnx-supertonic-3-tts-int8-2026-05-11/'; mc=SO.OfflineTtsModelConfig(); mc.num_threads=2
        mc.supertonic=SO.OfflineTtsSupertonicModelConfig(*[m+q for q in ('duration_predictor.int8.onnx','text_encoder.int8.onnx','vector_estimator.int8.onnx','vocoder.int8.onnx','tts.json','unicode_indexer.bin','voice.bin')])
        V=SO.OfflineTts(SO.OfflineTtsConfig(model=mc)); cf=SO.GenerationConfig(); cf.sid=5; cf.num_steps=16; cf.speed=1.08; cf.extra={'lang':'de'}   # Stimme 5: vom Besitzer am 2.1.2027 gewaehlt
        w=TTS+'/sherpa-onnx-whisper-small/small-'
        RR=SO.OfflineRecognizer.from_whisper(encoder=w+'encoder.int8.onnx',decoder=w+'decoder.int8.onnx',tokens=w+'tokens.txt',language='de',tail_paddings=800)
        nm=lambda q:re.sub(r'[^a-zäöüß0-9 ]','',q.lower()).strip(); DUR=[];LS=[];clips=[];T=0;bad=[]
        for i,x0 in enumerate(s.sc):
            p=.5 if i else .15; ls=[]; k=0   # Szene 1 beginnt sofort
            for txt,n,*ref in x0['say']:
                ref=ref[0] if ref else txt; best=None
                for tr in range(9):
                    ch=V.generate(txt,cf); sr=ch.sample_rate; x=np.array(ch.samples,dtype=float)
                    z=np.where(abs(x)>.012)[0]; x=x[max(0,z[0]-2200):z[-1]+3000]; x[:200]*=np.linspace(0,1,200); x[-1200:]*=np.linspace(1,0,1200)
                    st=RR.create_stream(); st.set_option('max_tokens_per_second','20'); st.accept_waveform(sr,np.pad(x,sr//2).astype('f')); RR.decode_stream(st)
                    q=difflib.SequenceMatcher(None,nm(ref),nm(st.result.text)).ratio()
                    if best is None or q>best[0]: best=(q,x,st.result.text)
                    if q>.995: break
                q,x,h=best; D=len(x)/sr; print(f'{i} {q:.2f} {D:.2f}s | {ref} | {h}')
                if q<.9: bad.append((ref,h))
                ln=x0['txt'][k:k+n]; tot=sum(map(len,ln)) or 1; c=0
                for u in ln: ls.append(round(p+D*c/tot-.08,2)); c+=len(u)
                k+=n; np.save(f'{s.w}/c{len(clips)}.npy',x); clips.append(round(T+p,3)); p+=D+.4
            d=math.ceil(max(x0.get('min',4),p+(.6 if x0.get('outro') else .35))*FPS)/FPS; DUR.append(d); LS.append(ls); T+=d
        s.J=dict(DUR=DUR,LS=LS,clips=clips,sr=sr); json.dump(s.J,open(s.w+'/time.json','w')); print(f'Laenge {T:.1f}s'); 
        if bad: print('UNDEUTLICH, Satz umformulieren oder Aussprache anders schreiben:',bad)
        assert T<=50,'Zu lang (Ziel 40 bis 45 s, hoechstens 50 s): Text kuerzen'
    def scene(s,i): return leer() if s.sc[i].get('outro') else s.m.setup(i)
    def frame(s,q,i,t,c):
        x=s.sc[i]; d=s.J['DUR'][i]; p=t/d; ls=s.J['LS'][i]
        if x.get('outro'):
            sky(c,W,H,[(0,INK),(1,mix(INK,RED,.3))]); glow(c,540,760,760,RED,.45); e=ease(t/.7); clock(c,540,760,270*(.85+.15*e),8+max(0,1-t/.8)*-1.5,horizon=True)
            text(c,'Damals um Acht',540,1210,104,CREAM,ease((t-ls[0])/.5)); a=ease((t-ls[1])/.5)
            text(c,'In welchem Jahr',540,1350,66,AMB,a); text(c,'wachst du morgen auf?',540,1430,66,AMB,a)
        else:
            F=max([0]+[math.exp(-(t-b)*6) for b in x.get('booms',[]) if t>=b])
            c.save(); put(c,q.bg); s.m.draw(q,i,t,p,c,F); c.restore()
            if F: c.set_source_rgba(1,.95,.85,F*.13); c.paint()
            if not hasattr(s,'sh'): s.sh=L(W,H,shade)
            put(c,s.sh); h=x.get('hours',8); clock(c,540,235,66,h(t) if callable(h) else h)
            for k,l in enumerate(x['txt']):
                e=ease((t-ls[k])/.35)
                if e>0: text(c,l,540,425+k*108+26*(1-e),x['size'],mix(AMB,CREAM,.25) if x.get('hl')==k else CREAM,e)
        if t<.12 and i: c.set_source_rgba(*INK,1-t/.12); c.paint()
    def stills(s):
        o,c=surf(W,H); n=0
        for f in os.listdir(s.w):
            if f.startswith('s_'): os.remove(f'{s.w}/{f}')
        for i in range(s.n):
            q=s.scene(i)
            for u in(.3,.9): s.frame(q,i,s.J['DUR'][i]*u,c); o.write_to_png(f'{s.w}/s_{n:02d}.png'); n+=1
        subprocess.run(['ffmpeg','-v','error','-y','-i',f'{s.w}/s_%02d.png','-vf',f'scale=270:-1,tile={(n+2)//3}x3','-frames:v','1',f'{s.w}/bogen.png'],check=True); print('Kontaktbogen:',f'{s.w}/bogen.png')
    def video(s,idx):
        o,c=surf(W,H)
        for i in idx:
            q=s.scene(i); t0=f'{s.w}/t{i}.mp4'
            P=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgra -s {W}x{H} -r {FPS} -i - -vf format=yuv420p -c:v libx264 -crf 19 -preset veryfast -threads 1 {t0}'.split(),stdin=subprocess.PIPE)
            for n in range(round(s.J['DUR'][i]*FPS)): s.frame(q,i,n/FPS,c); o.flush(); P.stdin.write(o.get_data())
            P.stdin.close(); assert P.wait()==0; os.rename(t0,f'{s.w}/v{i}.mp4')
    def sound(s):
        import wave; DUR=s.J['DUR']; T=sum(DUR); N=int(T*R); o=np.zeros(N+R*8); st=np.cumsum([0]+DUR); g=np.random.default_rng(1)
        def add(t,x,a=1): i=int(t*R); x=x[:len(o)-i]; o[i:i+len(x)]+=x*a
        tt=lambda d:np.arange(int(d*R))/R
        def bell(f,d=4): t=tt(d); return sum(a*np.sin(2*np.pi*f*r*t)*np.exp(-t*k) for r,a,k in((.5,.5,.8),(1,1,1.2),(1.19,.6,1.6),(1.5,.35,2),(2,.5,2.4),(2.74,.25,4),(3.76,.12,6)))*np.minimum(1,t*400)
        def lp(x,fc): Fq=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/R); return np.fft.irfft(Fq/(1+(f/fc)**4),len(x))
        def boom(): t=tt(2.6); n=lp(g.standard_normal(len(t)),240); n/=abs(n).max(); return n*np.exp(-t*2.2)*np.minimum(1,t*200)+.8*np.sin(2*np.pi*(42*t+9*(1-np.exp(-t*9))))*np.exp(-t*3)
        def pad(fs,d,b=5):
            t=tt(d); x=0
            for f in fs:
                for e in(.997,1,1.004): x=x+sum(np.sin(2*np.pi*f*e*h*t+h*e)/h**1.6 for h in range(1,b))
            return x*np.minimum(1,t/.8)*np.minimum(1,(d-t)/.9)/len(fs)
        def noise(d,fc): t=tt(d); n=lp(g.standard_normal(len(t)),fc); return n/abs(n).max()*np.minimum(1,t/.5)*np.minimum(1,(d-t)/.5)
        def hoofs(d):
            y=np.zeros(int((d+.5)*R)); u=0
            while u<d-.3:
                for q in(0,.11,.22): h=tt(.12); j=int((u+q)*R); y[j:j+len(h)]+=np.sin(2*np.pi*g.uniform(75,105)*h)*np.exp(-h*38)
                u+=.449
            return y
        def steps(d):
            y=np.zeros(int((d+.5)*R)); u=0
            while u<d-.2: h=tt(.07); j=int(u*R); y[j:j+len(h)]+=lp(g.standard_normal(len(h)),900)*np.exp(-h*60)*g.uniform(.5,1); u+=g.uniform(.06,.16)
            return y
        for k in range(8): add(.15+k*.62,bell(330),.16)
        for i,x in enumerate(s.sc):
            add(max(0,st[i]-.35),pad(x.get('chord') or CH[i%6],DUR[i]+.9),.085)
            for b in x.get('booms',[]): add(st[i]+b+.12,boom(),.42)
            for kind in x.get('sfx',[]):   # rumble, rain, hoofs, steps, bells, wind
                d=DUR[i]
                if kind=='rumble': add(st[i],noise(d,70),.5)
                if kind=='rain': add(st[i],noise(d,5000)-noise(d,900)*.5,.10)
                if kind=='wind': add(st[i],noise(d,420),.16)
                if kind=='hoofs': add(st[i],hoofs(d),.24)
                if kind=='steps': add(st[i],steps(d),.22)
                if kind=='bells': [add(st[i]+.1+k*.5,bell((523.3,392,659.3)[k%3]),.10) for k in range(int(d/.5))]
        tk=tt(.05); [add(k+.9,np.sin(2*np.pi*2100*tk)*np.exp(-tk*140),.055) for k in range(int(st[min(4,s.n-1)]))]
        add(st[-2]+.7,bell(330,5),.24); o=o[:N]; o[-int(R*1.2):]*=np.linspace(1,0,int(R*1.2))
        ir=g.standard_normal((2,int(R*1.6)))*np.exp(-np.arange(int(R*1.6))/R*3.8); ln=N+ir.shape[1]; cv=lambda a,fc:np.array([np.fft.irfft(np.fft.rfft(a,ln)*np.fft.rfft(lp(q,fc),ln),ln)[:N] for q in ir])
        w=cv(o,3500); w*=.35*abs(o).max()/abs(w).max(); x=np.tanh((o+w)*1.3); x*=.89/abs(x).max(); v=np.zeros(N)
        for k,t0 in enumerate(s.J['clips']):
            c=np.load(f'{s.w}/c{k}.npy'); sr=s.J['sr']; n=int(len(c)*R/sr); c=np.interp(np.arange(n)*sr/R,np.arange(len(c)),c); i0=int(t0*R); c=c[:N-i0]; v[i0:i0+len(c)]+=c/np.sqrt(np.mean(c[abs(c)>.02]**2))
        v-=lp(v,75); v=np.tanh(v*.33)*.9; env=lp((abs(v)>.01).astype(float),1.6).clip(0,1); wv=cv(v,3000); wv*=.05*abs(v).max()/abs(wv).max()
        x=x*(.62-.42*env)+v*.75+wv; x*=.89/abs(x).max()
        f=wave.open(s.w+'/a.wav','wb'); f.setnchannels(2); f.setsampwidth(2); f.setframerate(R); f.writeframes((x.T*32767).astype('<i2').tobytes()); f.close()
    def join(s):
        open(s.w+'/l.txt','w').write(''.join(f"file 'v{i}.mp4'\n" for i in range(s.n))); os.makedirs(ROOT+'/videos',exist_ok=True); out=f"{ROOT}/videos/{s.name.replace('_','-')}.mp4"
        subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-i',s.w+'/l.txt','-i',s.w+'/a.wav','-map','0:v','-map','1:a','-c:v','copy','-af','loudnorm=I=-14:TP=-1.5','-ar','48000','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',out],check=True)
        r=json.loads(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration,size:stream=codec_name,width,height','-of','json',out],capture_output=True,text=True).stdout); d=float(r['format']['duration'])
        assert abs(d-sum(s.J['DUR']))<.3 and len(r['streams'])==2 and int(r['format']['size'])<95e6; print('FERTIG',out,f"{d:.1f}s {int(r['format']['size'])/1e6:.1f} MB")
if __name__=='__main__':
    p,m=sys.argv[1:3]; f=Film(p)
    if m=='stills': f.stills()
    elif m.startswith('v:'): f.video(map(int,m[2:].split(',')))
    elif m=='all':
        f.voice(); f.stills()
        P=[subprocess.Popen([sys.executable,__file__,p,'v:'+','.join(map(str,range(k,f.n,2)))]) for k in(0,1)]; f.sound(); assert all(q.wait()==0 for q in P); f.join()
