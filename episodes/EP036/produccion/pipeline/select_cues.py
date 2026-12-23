from pathlib import Path
import shutil,json,hashlib
root=Path(__file__).resolve().parent
selected={6:'retakes_123',11:'retakes_123',16:'retakes_123',17:'retakes_123',20:'retakes_123'}
orig=root/'original_cues';orig.mkdir(exist_ok=True)
out=root/'voice-cues'
for i,d in selected.items():
    source=root/d
    for name in [f'voz_{i:02}.wav',f'voz_{i:02}.json',f'asr_{i:02}.json',f'asr_medium_{i:02}.json']:
        if (out/name).exists() and not (orig/name).exists():shutil.copy2(out/name,orig/name)
        if (source/name).exists():shutil.copy2(source/name,out/name)
        elif (out/name).exists() and name.startswith('asr_'):(out/name).unlink()
for i in range(1,24):
    m=json.loads((out/f'voz_{i:02}.json').read_text())
    assert hashlib.sha256((out/f'voz_{i:02}.wav').read_bytes()).hexdigest()==m['sha256']
print('selected',selected)
