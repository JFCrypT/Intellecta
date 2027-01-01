"""Re-layout original CS032 data graphics; preserve equations and numerical examples."""
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
P=Path(__file__).resolve().parent.parent
D=P/'cs_v4';D.mkdir(exist_ok=True)
W=1080;BG=(7,26,40) # sampled original background below title
FONT='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
BOLD='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
titles=[
 ("Dos ángulos. ¿Dónde llega la punta?", "Cinemática directa · brazo plano con dos articulaciones rotacionales"),
 ("Dos posturas. Una misma punta.", "Cinemática inversa · ¿qué ángulos llevan al objetivo?"),
 ("¿Por qué pierde una dirección?", "Jacobiano y singularidades · velocidades instantáneas"),
 ("De A a B sin saltar de rama", "Trayectoria cartesiana · comprobación geométrica")
]
white='#F5F8FA';muted='#A7BEC9';cyan='#35E4DE';amber='#FFC66D'
def fit(draw,label,maxw,bold,size):
    path=BOLD if bold else FONT
    f=ImageFont.truetype(path,size)
    while draw.textlength(label,font=f)>maxw and size>20:
        size-=1;f=ImageFont.truetype(path,size)
    return f
def write(draw,label,x,y,maxw,color,bold=False,size=48):
    f=fit(draw,label,maxw,bold,size)
    draw.text((x,y),label,font=f,fill=color,anchor='lt')
for n,(title,sub) in enumerate(titles,1):
    im=Image.open(P/'cs_base'/f'CS032_v3.0_{n:02}.png').convert('RGB')
    assert im.size==(1080,1350)
    d=ImageDraw.Draw(im); bg=im.getpixel((20,170))
    d.rectangle((40,95,1040,216),fill=bg)
    write(d,title,55,109,970,white,True,53)
    write(d,sub,55,178,970,muted,False,31)
    # concise slide-forward prompts: do not alter graphs/equations.
    if n==1:
        write(d,'Deslizá: ¿y si conocemos la posición y no los ángulos?',65,1231,950,cyan,True,27)
    elif n==2:
        # Clarify that the small central disk is excluded; preserve base geometry.
        d.rectangle((555,619,1008,678),fill=im.getpixel((990,670)))
        write(d,'Giro libre ideal',565,622,430,muted,False,28)
        write(d,'r < 0,05 m: no alcanzable',565,654,440,amber,True,25)
        write(d,'Siguiente: ¿qué pasa si el brazo se extiende?',65,1231,950,cyan,True,27)
    elif n==3:
        write(d,'Siguiente: cómo calcular una trayectoria dentro del alcance.',65,1233,950,cyan,True,26)
    elif n==4:
        write(d,'Guardá esta ficha para resolver ejercicios de cinemática.',65,1233,950,cyan,True,27)
    im.save(D/f'CS032_v4.0_{n:02}.png')
