import base64,subprocess,os
from playwright.sync_api import sync_playwright
F='/home/claude/demo/web/public'
b=lambda p:base64.b64encode(open(p,'rb').read()).decode()
css=f"""@font-face{{font-family:Sora;src:url(data:font/woff2;base64,{b(F+'/fonts/sora.woff2')});font-weight:100 900}}
@font-face{{font-family:Manrope;src:url(data:font/woff2;base64,{b(F+'/fonts/manrope.woff2')});font-weight:100 900}}
*{{margin:0;box-sizing:border-box}}body{{width:1080px;background:transparent;font-family:Manrope;color:#fff;overflow:hidden;position:relative}}
.h{{font-family:Sora;font-weight:800;line-height:1.12;letter-spacing:-.02em;text-shadow:0 3px 24px rgba(5,20,32,.55)}}
b{{color:#FF7A5C;font-weight:800}}.y{{color:#FFD28A}}"""
logo='data:image/svg+xml;base64,'+b(F+'/img/logo-reverse.svg')
G='background:linear-gradient(180deg,rgba(8,28,42,.86) 0,rgba(8,28,42,.62) 24%,rgba(8,28,42,0) 48%,rgba(8,28,42,0) 80%,rgba(8,28,42,.5) 100%)'
S=[("Estocolmo, en diciembre.","A las tres<br><b>ya no hay sol.</b>"),("Alguien busca piso","<b>con sol.</b>"),("El tuyo,","<span class=y>por ejemplo.</span>"),("Escribe a tu agencia.","<b>En sueco.</b>"),("Tú estás enseñando otro piso.","<b>No puedes<br>contestar.</b>"),("Shorelit sí.","<b>Y en sueco.</b>"),("Y tú recibes el resumen.","<span class=y>En español.</span>")]
card="""<div style="position:absolute;left:80px;right:150px;top:1010px;background:#fff;border-radius:34px;padding:38px;color:#0C2A3D;box-shadow:0 20px 60px rgba(0,0,0,.35);font-size:38px;line-height:1.3;font-weight:600">
<div style="font-size:27px;letter-spacing:.05em;font-weight:800;color:#0E7C76;margin-bottom:22px">ASISTENTE DE LA AGENCIA · IA</div>
<div style="background:#EEF7F5;border-radius:24px;padding:20px 26px;margin-left:150px">Hej! Har lägenheten hiss?</div>
<div style="background:#0E7C76;color:#fff;border-radius:24px;padding:22px 26px;margin-top:18px;margin-right:40px">Hej! Ja, det finns hiss. Vill du se lägenheten på lördag kl. 11?</div>
<div style="font-size:31px;color:#3b5364;margin-top:22px">«Tiene ascensor?»<br>«Sí. Quiere ver el piso el sábado a las 11?»</div></div>
<div style="position:absolute;left:80px;bottom:230px;font-size:32px;font-weight:700;background:rgba(8,28,42,.8);padding:10px 20px;border-radius:14px">Demo con datos de ejemplo</div>"""
with sync_playwright() as p:
    br=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);pg=br.new_page(viewport=dict(width=1080,height=1920))
    def shot(body,out,h=1920,t=True):
        pg.set_viewport_size(dict(width=1080,height=h));pg.set_content(f'<style>{css}body{{height:{h}px}}</style>{body}');pg.evaluate('document.fonts.ready');pg.wait_for_timeout(120)
        pg.screenshot(path=out,omit_background=t)
    for i,(a,c) in enumerate(S):
        sz='font-size:84px'
        extra='<div style="position:absolute;left:80px;bottom:230px;font-size:32px;opacity:.9;text-shadow:0 2px 8px #000">Imágenes de archivo</div>' if i==0 else ''
        shot(f'<div style="position:absolute;inset:0;{G}"></div><div class=h style="position:absolute;left:80px;right:100px;top:240px;{sz}">{a}<br><span style="visibility:hidden">{c}</span></div>{extra}',f'o{i}a.png')
        shot(f'<div class=h style="position:absolute;left:80px;right:100px;top:240px;{sz}"><span style="visibility:hidden">{a}</span><br>{c}</div>'+(card if i==5 else ''),f'o{i}b.png')
    shot(f'<div style="position:absolute;inset:0;background:#0E7C76"></div><div class=h style="position:absolute;left:80px;right:110px;top:560px;font-size:98px;text-shadow:none">De qué país te escriben más?</div><div style="position:absolute;left:80px;top:830px;font-size:50px;font-weight:700;color:#FFD28A">Ponlo en comentarios.</div><img src="{logo}" style="position:absolute;left:80px;bottom:330px;height:96px">','fin.png',t=False)
    C=[("8807710","","Fuera nieva.<br><b style='color:#FFD28A'>Está mirando tu piso.</b>","5 datos que tu ficha tiene que contestar antes de que pregunte.","50% 100%"),
    ("17653072","1","Cuánto sol da en enero","Orientación y a qué hora se va el sol de la terraza.","50% 60%"),
    ("31871398","2","Cómo se calienta en invierno","Qué calefacción tiene y si el aire también da calor.","50% 60%"),
    ("33739349","3","A cuánto está todo","Playa, supermercado y aeropuerto, en minutos reales.","45% 50%"),
    ("4093855","4","Qué se paga aunque no vaya","Comunidad, IBI y basuras, en euros al año.","50% 80%"),
    ("7489096","5","Cuándo puede verlo","Dos huecos concretos. Un «cuando quieras» no cierra una visita.","50% 0%")]
    import glob
    for i,(im,n,t,s,pos) in enumerate(C):
        f=glob.glob(f'fotos/*{im}.jpg')[0]
        num=f'<div style="display:inline-block;background:#FF7A5C;color:#0C2A3D;font-family:Sora;font-weight:800;font-size:44px;border-radius:50%;width:84px;height:84px;line-height:84px;text-align:center;margin-bottom:26px">{n}</div>' if n else '<div style="display:inline-block;background:#FF7A5C;color:#0C2A3D;font-weight:800;font-size:28px;border-radius:40px;padding:12px 26px;margin-bottom:28px">Para agentes inmobiliarios</div>'
        shot(f'<div style="position:absolute;inset:0;background:url(data:image/jpeg;base64,{b(f)}) {pos}/cover"></div><div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(8,28,42,.9) 0,rgba(8,28,42,.72) 34%,rgba(8,28,42,0) 62%,rgba(8,28,42,.78) 100%)"></div><div style="position:absolute;left:90px;right:90px;top:90px">{num}<div class=h style="font-size:{86 if i==0 else 78}px">{t}</div><div style="font-size:40px;line-height:1.35;font-weight:600;margin-top:24px">{s}</div></div><img src="{logo}" style="position:absolute;left:90px;bottom:96px;height:56px">',f'c{i+1}.png',1350,False)
    shot(f'<div style="position:absolute;inset:0;background:#0E7C76"></div><div class=h style="position:absolute;left:90px;right:90px;top:300px;font-size:92px;text-shadow:none">Cuál de los cinco te preguntan más?</div><div style="position:absolute;left:90px;right:90px;top:650px;font-size:44px;line-height:1.35;font-weight:600">Pon el número en comentarios y guarda la lista para tu próxima ficha.</div><img src="{logo}" style="position:absolute;left:90px;bottom:96px;height:56px">','c7.png',1350,False)
    br.close()
