"""Migrar la antigua carpeta local sin perder archivos ni sobrescribir versiones."""
from pathlib import Path
import hashlib
import shutil


def digest(path):
    with path.open('rb') as f:
        return hashlib.file_digest(f, 'sha256').hexdigest()


def migrar(raiz):
    raiz = Path(raiz).resolve()
    vieja = raiz / 'audiovisuales'
    if not vieja.exists():
        return 0
    archivos = sorted(p for p in vieja.rglob('*') if p.is_file())
    for p in archivos:
        rel = p.relative_to(vieja)
        if len(rel.parts) >= 3 and rel.parts[0].startswith('EP'):
            ep, version, *resto = rel.parts
            destino = raiz / 'episodes' / ep
            if version != 'v0.1':
                destino = destino / 'versiones' / version
            destino = destino.joinpath(*resto)
        else:
            destino = raiz / 'references' / 'respaldo_migracion' / rel
        if destino.exists() and digest(destino) != digest(p):
            destino = destino.with_name(f'{destino.stem}_respaldo_{digest(p)}{destino.suffix}')
        destino.parent.mkdir(parents=True, exist_ok=True)
        if not destino.exists():
            shutil.copy2(p, destino)
        if digest(p) != digest(destino):
            raise RuntimeError(f'No coincide la copia de {p}; original conservado')
        p.unlink()
    # No borrar recursivamente: cualquier archivo inesperado queda conservado.
    for d in sorted(vieja.rglob('*'), key=lambda x: len(x.parts), reverse=True):
        if d.is_dir():
            d.rmdir()
    vieja.rmdir()
    return len(archivos)


if __name__ == '__main__':
    print(f'Archivos migrados y verificados: {migrar(Path(__file__).resolve().parents[1])}')
