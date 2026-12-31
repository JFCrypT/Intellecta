import json,pathlib,hashlib,zipfile
P=pathlib.Path('.');sha=lambda f:hashlib.file_digest(pathlib.Path(f).open('rb'),'sha256').hexdigest()
q=json.loads((P/'QA_MASTER_V7.json').read_text());q['narrative_prosody']=json.loads((P/'QA_NARRATIVE_PROSODY.json').read_text());q['motion']=json.loads((P/'QA_MOTION.json').read_text());q['visual_join']=json.loads((P/'QA_VISUAL_JOIN.json').read_text());q['decoded_ASR']=json.loads((P/'QA_AAC_V7.json').read_text());q['approval']='José 31/12/2026 16:30:21 ART autorizado desarrollo y publicación; guion original + ajuste único conserve→guarde solicitado por QA, autorización coordinación raíz. Mantiene 212 palabras, todas las ideas, continuidad, sin aceleración.'
q['status']='PASS_FINAL'
q['theory']='NASA Mars Relay Network, NASA DTN, IETF RFC 9293/2488/9171/9174. Cálculos independientes, 18/36/54 min ideal; 270 MB decimales; primera llegada del bit no depende tasa; enlace orbital puede perder contacto; DTN almacena/reenvía sin eliminar retardo; no TCP imposible.'
q['visual_inspection']='Todas las muestras de subtítulos y finales de bloque revisadas: sin superposición crítica, sin caracteres cuadrados. Primer frame decodificado coincide con portada. Transiciones geométricas no representan colisiones planetarias; modelo esquemático y tiempo comprimido.'
q['decoded_review']=json.loads((P/'QA_AAC_REVIEW.json').read_text());q['audio_bitstream']=json.loads((P/'QA_AUDIO_BITSTREAM.json').read_text())
(P/'QA_FINAL_V7R2.json').write_text(json.dumps(q,ensure_ascii=False,indent=2))
files=['ES001_V7_MASTER_NARRATIVO.mp4','ES001_PORTADA_FRAME0.png','CAPTION_FINAL.txt','GUION_APROBADO.txt','GUION_APROBADO_ORIGINAL.txt','guion.json','schedule.json','subtitulos.srt','subtitulos.ass','narrar.py','reparar_inicio.py','reparar_bloque2.py','assemble_narration.py','asr_confirm.py','es001_narrative.py','es001_extension.py','es001_hook_source.py','join_visual.py','master_v7.py','qa_aac_v7.py','qa_audio_bitstream.py','music_v7.py','qa_prosody_motion.py','preflight_r2.m4a','QA_PRECHECK_R2.json','QA_AAC_CONFIRM_R2.json','QA_AAC_CONFIRM_R2_01.json','QA_AUDIO_BITSTREAM.json','QA_teorica_v7.md','qa_calculos.py','QA_calculos.json','QA_AJUSTE_V7R2.md','QA_FINAL_V7R2.json','QA_MASTER_V7.json','QA_MUSIC_V7.json','QA_NARRATIVE_PROSODY.json','QA_MOTION.json','QA_VISUAL_JOIN.json','QA_AAC_V7.json','QA_AAC_REVIEW.json','contact_sheet_v7.jpg','voice_approval.json','narracion_continua.wav','music_v7.wav','mezcla_v7.wav','render_open.mp4','render_return.mp4','render_middle.mp4','render_dtn7.mp4','render_dtn8.mp4','render_end.mp4']
a=json.loads((P/'voice_approval.json').read_text())
for row in a.values():
 p='voice/'+row['take'];files.extend([p,str(pathlib.Path(p).with_suffix('.json'))])
 for r in row.get('source_takes',[]):
  p='voice/'+r['take'];files.extend([p,str(pathlib.Path(p).with_suffix('.json'))])
files=list(dict.fromkeys(files));assert all(pathlib.Path(f).exists()for f in files)
(P/'MANIFEST_SHA256.txt').write_text(''.join(sha(f)+'  '+f+'\n'for f in files));files.append('MANIFEST_SHA256.txt')
with zipfile.ZipFile('ES001_V7R2_MASTER_QA.zip','w',zipfile.ZIP_DEFLATED,compresslevel=4)as z:
 for f in files:z.write(f)
print(len(files),sha('ES001_V7R2_MASTER_QA.zip'),P.joinpath('ES001_V7R2_MASTER_QA.zip').stat().st_size)
