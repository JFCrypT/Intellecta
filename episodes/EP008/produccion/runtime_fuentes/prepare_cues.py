import json, pathlib, os
root=pathlib.Path(__file__).parent
src=pathlib.Path(os.environ.get('INTELLECTA_EP008_SOURCE',str(root.parent/'ep008-repo/episodes/EP008/produccion')))
old=json.loads((src/'cues_provisionales.json').read_text())
groups=[
[ '¿Cómo pueden Alicia y Bruno acordar un secreto','si cualquiera puede escuchar la conversación?', 'Diffie–Hellman permite hacerlo sin transmitir ese secreto.'],
['Primero acuerdan un número primo y un generador públicos.','Para ver las cuentas, usamos veintitrés y cinco.','Alicia elige seis en privado; Bruno, quince.'],
['Alicia eleva cinco a la sexta potencia','y calcula el resto al dividir por veintitrés.','Obtiene ocho.','Bruno hace lo mismo con quince y obtiene diecinueve.'],
['Intercambian únicamente esos dos resultados.','Pero acá viene lo interesante:','¿cómo llegan ambos al mismo secreto sin compartir sus exponentes privados?'],
['Alicia eleva diecinueve a seis; Bruno, ocho a quince.','Ambos calculan módulo veintitrés y obtienen dos.','Es la misma potencia: cinco elevado al producto de sus exponentes.'],
['Con números tan chicos cualquiera puede probar las posibilidades.','En grupos criptográficos adecuados, obtener el secreto compartido','a partir de los datos públicos es computacionalmente difícil','para un adversario clásico.'],
['Pero Diffie–Hellman, por sí solo, no autentica a los participantes.','Los protocolos reales autentican el intercambio','y derivan claves con una función especial.','Esas claves permiten cifrar datos, por ejemplo, con AES.']
]
new=[{'scene':i,'text':t} for i,g in enumerate(groups,1) for t in g]
assert ' '.join(x['text'] for x in old)==' '.join(x['text'] for x in new)
(root/'cues_selected.json').write_text(json.dumps(new,ensure_ascii=False,indent=2))
print(len(new),'cues exactos')
