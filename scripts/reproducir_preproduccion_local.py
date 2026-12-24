"""Recrear preproducción visual sin audio ni publicación y cotejar SHA si existe."""
import argparse, hashlib, importlib, json, re, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
# Adaptadores explícitos, no extrapolar automáticamente a cualquier tema.
SCENES={'EP012':(7,{}),'EP013':(9,{}),'EP014':(9,{i:.75 for i in range(1,10)}),
        'EP035':(8,{7:.87}),'EP036':(8,{4:.85/2.4}),'EP037':(10,{}),'EP041':(7,{})}

def run(ep,output):
    if ep not in SCENES: raise ValueError('Episodio sin adaptador visual reproducible')
    directory=ROOT/'episodes'/ep/'produccion'
    output=Path(output).resolve()
    if not output.is_relative_to(ROOT/'build'): raise ValueError('Salida solo bajo build/ (fuera de Git)')
    output.mkdir(parents=True,exist_ok=True)
    expected={}
    manifest=directory/'FOTOGRAMAS_SHA256.txt'
    if not manifest.is_file(): manifest=directory/'SHA256_FOTOGRAMAS.txt'
    if manifest.is_file():
        for line in manifest.read_text().splitlines():
            if not line.strip():continue
            sha,path=line.split(maxsplit=1)
            if not re.fullmatch('[0-9a-fA-F]{64}',sha):raise ValueError('SHA inválido')
            expected[Path(path.lstrip('*')).name]=sha.lower()
    corrections={}
    if ep=='EP014':
        # El cierre publicado documentó una única corrección tipográfica de nabla.
        ev=json.loads((directory/'QA_EVIDENCE.json').read_text())
        def find_patch(obj):
            if isinstance(obj,dict):
                if 'nabla_patch' in obj:return obj['nabla_patch']
                for value in obj.values():
                    result=find_patch(value)
                    if result is not None:return result
            return None
        patch=find_patch(ev)
        if not patch or not re.fullmatch('[0-9a-f]{64}',patch['corrected_frame_sha256']):
            raise ValueError('Falta SHA de corrección final EP014')
        name='EP014_02.png';corrections[name]={'original_manifest':expected[name],'final_qa':patch['corrected_frame_sha256']}
        expected[name]=patch['corrected_frame_sha256']
    if ep=='EP014' and not (ROOT/'assets/vortice_openai.png').is_file():
        raise FileNotFoundError('EP014 requiere assets/vortice_openai.png de la copia privada autorizada; no reconstruir ni sustituir.')
    sys.path.insert(0,str(directory))
    try:
        mod=importlib.import_module('render')
        total,overrides=SCENES[ep]
        result=[]
        for i in range(1,total+1):
            frame=mod.frame(i,overrides.get(i,1.))
            if frame.size!=(1080,1920):raise ValueError('Tamaño incorrecto')
            path=output/f'{ep}_{i:02}.png';frame.save(path)
            sha=hashlib.sha256(path.read_bytes()).hexdigest()
            result.append({'name':path.name,'sha256':sha,'expected':expected.get(path.name),
                           'matches':sha==expected[path.name] if path.name in expected else None})
        match=all(r['matches'] is True for r in result) and len(expected)==total
        report={'episode':ep,'frames':result,'exact_manifest_match':match,
                'state':'PASS EXACTO' if match else ('SIN MANIFIESTO' if not expected else 'DIFERENCIA: revisar activos y dependencias'),
                'documented_corrections':corrections,'published':False,'audio_generated':False}
        (output/'REPRODUCCION.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
        if expected and not match:raise RuntimeError('No coincide con versión aprobada; no usar como final')
        return report
    finally:
        sys.path.remove(str(directory))

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('episode',choices=SCENES);args=p.parse_args()
    print(json.dumps(run(args.episode,ROOT/'build/local'/args.episode/'frames'),ensure_ascii=False,indent=2))
if __name__=='__main__':main()
