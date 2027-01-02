"""Final five-slide CS055 candidate. Preserve base diagrams; insert elementary matrices."""
from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
D=Path('cs055_v4');D.mkdir(exist_ok=True)
src=Path('cs055');bg='#071A28';wh='#F5F8FA';cy='#35E4DE';am='#FFC66D';mt='#A7BEC9'
inter='/usr/share/fonts/truetype/artifacts/inter/Inter_400Regular.ttf'
bold='/usr/share/fonts/truetype/artifacts/inter/Inter_700Bold.ttf'
math='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
def font(p,size):return ImageFont.truetype(p,size)
for n,j in [(1,1),(2,2),(3,4),(4,5)]:
 im=Image.open(src/f'CS055_CANDIDATO_{n:02}.png').convert('RGB');d=ImageDraw.Draw(im);d.rectangle((35,1225,1045,1320),fill=bg)
 d.text((60,1243),f'CS055   •   {j}/5      Guardá para resolver ejercicios.',font=font(bold,33),fill=am)
 im.save(D/f'CS055_v4_{j:02}.png')
im=Image.new('RGB',(1080,1350),bg);d=ImageDraw.Draw(im)
d.text((60,36),'INTELLECTA  /  ROBÓTICA MATEMÁTICA II',font=font(bold,30),fill=cy)
d.text((60,100),'Matrices elementales',font=font(bold,62),fill=wh)
d.text((60,185),'Convención activa · mano derecha · vectores columna',font=font(inter,34),fill=mt)
rows=[
 ('Rx(α)',[['1','0','0'],['0','cos α','−sen α'],['0','sen α','cos α']],'Eje x  ·  α en rad'),
 ('Ry(α)',[['cos α','0','sen α'],['0','1','0'],['−sen α','0','cos α']],'Eje y  ·  α en rad'),
 ('Rz(α)',[['cos α','−sen α','0'],['sen α','cos α','0'],['0','0','1']],'Eje z  ·  α en rad')]
for j,(label,mat,note) in enumerate(rows):
 y=257+315*j
 d.rounded_rectangle((49,y,1031,y+296),radius=23,fill='#102B3A',outline='#25424F',width=2)
 d.text((80,y+20),label,font=font(bold,43),fill=cy)
 d.text((80,y+78),note,font=font(inter,34),fill=mt)
 left,right=390,961;top=y+34;bot=y+243
 d.line([(left+20,top),(left,top),(left,bot),(left+20,bot)],fill=wh,width=4)
 d.line([(right-20,top),(right,top),(right,bot),(right-20,bot)],fill=wh,width=4)
 for r,row in enumerate(mat):
  for c,t in enumerate(row):d.text((left+105+c*175,top+38+r*65),t,font=font(math,37),fill=wh,anchor='mm')
d.text((60,1243),'CS055   •   3/5      Guardá las tres matrices.',font=font(bold,33),fill=am)
im.save(D/'CS055_v4_03.png')
