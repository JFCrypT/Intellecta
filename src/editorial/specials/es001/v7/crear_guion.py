import json,pathlib
rows=[
"Imaginá que mandás un mensaje a Marte y pasan dieciocho minutos antes de que llegue. No es una falla de la red: la señal viaja a la velocidad de la luz y la distancia cambia con las órbitas.",
"Si tomamos esos dieciocho minutos de ejemplo, la respuesta tarda otros dieciocho en volver. Ahora pensá qué le pasa a TCP:",
"antes de establecer la conexión, los extremos intercambian tres mensajes. El primero llega a Marte a los dieciocho minutos,",
"el segundo vuelve a la Tierra a los treinta y seis, y el último llega a Marte a los cincuenta y cuatro, sin contar otros retardos ni pérdidas.",
"¿Y si aumentamos la tasa de transmisión? Podemos mandar más datos por segundo, pero el primer bit no llega antes.",
"Para aprovechar un enlace de un megabit por segundo con ese tiempo de ida y vuelta, haría falta mantener unos doscientos setenta megabytes en vuelo, sin confirmar.",
"Y si el enlace se interrumpe, esperar la confirmación se vuelve aún más difícil.",
"Por eso las redes tolerantes a demoras e interrupciones permiten que un nodo conserve los datos y los reenvíe cuando recupere contacto.",
"TCP no está prohibido en Marte: lo que cambia es cómo diseñamos la comunicación. A la velocidad de la luz no podemos ganarle."]
assert all(len(x)<=200 for x in rows)
text=" ".join(rows[:4])+"\n\n"+" ".join(rows[4:])
Path=pathlib.Path
Path("GUION_APROBADO.txt").write_text(text+"\n")
res=[{"id":i+1,"display":t,"spoken":t.replace("TCP","te ce pe"),"words":len(t.split())}for i,t in enumerate(rows)]
# Fonética inequívoca de las siglas y unidad de información, sin omitir idea ni transición.
res[5]["spoken"]=res[5]["spoken"].replace("megabytes","mega báits")
Path("guion.json").write_text(json.dumps(res,ensure_ascii=False,indent=2))
print(len(text.split()),[(x["id"],len(x["spoken"]),x["words"])for x in res])
