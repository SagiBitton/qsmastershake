# puts a spoken voice (flite "slt", raised a little so it sounds like a cartoon) over the finished story videos; the music dips while it talks
import subprocess,os
S={
'game':('Story 1 game',[(.15,'Rush hour! Can you keep up?',3.4),(3.75,'Tap!',1.2),(5.05,'Blend!',1.2),(6.35,'Serve!',1.4),(8.3,'Play free! Link in bio!',2.2)]),
'beaches':('Story 2 beaches',[(.15,'Shake your way around the world!',3.5),(4.0,'Thailand!',1.3),(5.45,'Brazil!',1.3),(6.9,'Greece!',1.3),(8.5,'Play free! Link in bio!',2.2)]),
'shakes':('Story 3 shakes',[(.15,'Collect every shake!',3.5),(3.95,'A secret shake! What is it?',3.6),(8.2,'Play free! Link in bio!',2.3)]),
'fruits':('Story 4 fruits',[(.15,'Find all the mega fruits!',3),(3.45,'Party mango!',1.5),(5.1,'Chill coconut!',1.5),(6.75,'Super strawberry!',1.5),(8.55,'Play free! Link in bio!',2.2)]),
'friends':('Story 5 friends',[(.15,'Who is first in line?',3),(3.65,'Make them happy!',3.8),(8.1,'Play free! Link in bio!',2.2)])}
run=lambda c:subprocess.run(c,check=True,capture_output=True,text=True)
dur=lambda f:float(run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]).stdout)
D='/home/claude/instagram/'
for k,(name,lines) in S.items():
    inp=[];flt=[];tags=''
    for i,(t,txt,mx) in enumerate(lines):
        f=f'vo/{k}{i}.wav';open('vo/t.txt','w').write(txt)
        run(['ffmpeg','-y','-f','lavfi','-i','flite=textfile=vo/t.txt:voice=slt','-af','aresample=48000,silenceremove=start_periods=1:start_threshold=-45dB,rubberband=pitch=1.22:tempo=1.0:formant=shifted,highpass=f=140,treble=g=5:f=3500,acompressor=threshold=-20dB:ratio=4:makeup=3,loudnorm=I=-15:TP=-2,aresample=48000','-ac','2',f])
        d=dur(f);print(k,txt,round(d,2),'max',mx,'' if d<=mx else 'TOO LONG')
        inp+=['-i',f];flt.append(f'[{i+1}:a]adelay={int(t*1000)}:all=1[v{i}]');tags+=f'[v{i}]'
    src=f'{D}{name}.mp4';o=f'{D}{name} voice.mp4'
    fc=';'.join(flt)+f';{tags}amix=inputs={len(lines)}:normalize=0,apad[vv];[vv]asplit[va][vb];[0:a]aresample=48000,volume=0.75[m];[m][va]sidechaincompress=threshold=0.03:ratio=8:attack=15:release=260[md];[md][vb]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.2,aresample=48000[a]'
    run(['ffmpeg','-y','-i',src,*inp,'-filter_complex',fc,'-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','192k','-t',str(dur(src)),'-movflags','+faststart',o])
    print(o,round(dur(o),2),os.path.getsize(o)//1000,'KB')
