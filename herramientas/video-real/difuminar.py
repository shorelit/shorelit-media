import subprocess,numpy as np
from PIL import Image,ImageFilter,ImageDraw
T=[1.5,2.2,2.9,3.6,4.35];k=1080/650
import sys
mode=sys.argv[1]
P=[([(365,277),(390,300),(436,338),(490,386),(559,451)],(66,104),.36),
([(433,193),(464,211),(518,237),(584,270),(675,310)],(32,46),1.0),
([(228,147),(244,167),(267,189),(294,220),(322,254)],(40,56),.5),
([(393,181),(418,198),(465,220),(525,259),(603,303)],(70,110),.25)]
T0=1.49
q=lambda L,off=0:[((x)/k,(y-900+off)/k) for x,y in L]
P.append((q([(552,867),(573,865),(595,863),(617,866),(640,869)]),(56,60),.2))
if mode=='berlin':
    T0=0;T=[0,.7,1.4,2.1,2.85]
    P=[(q([(424,285),(388,277),(352,293),(340,299),(342,305)],1520),(40,44),.4),(q([(784,230),(761,227),(749,246),(766,246),(808,252)],1520),(24,28),.5),(q([(562,235),(551,233),(533,246),(571,248),(629,251)],1520),(24,26),.5),(q([(1062,281),(1150,275),(1200,275),(1300,275),(1300,275)],1520),(46,46),.5)]
r=subprocess.Popen(('ffmpeg -v error -i '+sys.argv[2]+' -f rawvideo -pix_fmt rgb24 -').split(),stdout=subprocess.PIPE)
w=subprocess.Popen(('ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 1080x1920 -r 30 -i - -c:v libx264 -crf 14 -pix_fmt yuv420p '+sys.argv[3]).split(),stdin=subprocess.PIPE)
n=0
while True:
    b=r.stdout.read(1080*1920*3)
    if len(b)<1080*1920*3:break
    t=n/30;n+=1
    if t>=T0:
        im=Image.frombytes('RGB',(1080,1920),b);m=Image.new('L',im.size,0);d=ImageDraw.Draw(m)
        for pts,(a,z),h in P:
            x=np.interp(t,T,[p[0] for p in pts])*k;y=np.interp(t,T,[p[1] for p in pts])*k+900
            W=np.interp(t,[T[0],T[-1]],[a,z])*k*.62;H=max(W*h*1.15,18)
            d.rectangle([x-W,y-H,x+W,y+H],fill=255)
        b=Image.composite(im.filter(ImageFilter.GaussianBlur(14)),im,m.filter(ImageFilter.GaussianBlur(5))).tobytes()
    w.stdin.write(b)
w.stdin.close();w.wait()
