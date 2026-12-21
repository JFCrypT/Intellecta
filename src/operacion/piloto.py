"""Escenario reproducible de supervisión y cola, sin llamadas externas."""
import argparse
import json
from pathlib import Path
from .cola import Cola, FILTROS, PLATAFORMAS, hash_archivo

RAIZ = Path(__file__).resolve().parents[2]


def importar_ep001(cola, raiz=RAIZ, version="v0.2"):
    carpeta = raiz / "episodes/EP001/versiones" / version
    estado = json.loads((carpeta / "estado.json").read_text())
    video = carpeta / "media" / estado.get("archivo_video", "Intellecta_EP001_narrado.mp4")
    media_verificada = video.is_file() and hash_archivo(video) == estado["sha256"]
    if video.is_file() and not media_verificada:
        raise ValueError("El archivo de EP001 no coincide con su hash registrado")
    filtros = dict.fromkeys(FILTROS)
    filtros["sincronizacion"] = estado["subtitle_sync_phrase_level_pass"]
    filtros["formato"] = estado["video_format_pass"]
    return cola.registrar(f"EP001-{version}", "Péndulo invertido", version, estado["sha256"],
                          filtros, {"estado_archivado": estado,
                                    "referencia": f"episodes/EP001/versiones/{version}/estado.json",
                                    "media_verificada": media_verificada})


def demo(cola):
    importar_ep001(cola)
    if (RAIZ / "episodes/EP001/versiones/v0.3/estado.json").is_file():
        importar_ep001(cola, version="v0.3")
    cola.registrar("DEMO-001", "Caso ficticio de integración", "prueba",
                   "a"*64, dict.fromkeys(FILTROS, True),
                   {"advertencia": "Filtros ficticios; no es contenido real"}, simulacion=True)
    for plataforma in PLATAFORMAS:
        cola.programar_simulacion("DEMO-001", plataforma)
    while trabajo := cola.reclamar():
        cola.publicar_simulado(trabajo)
        cola.completar(trabajo)
    return cola.resumen()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--db", type=Path, default=Path("build/operacion/piloto.sqlite3"))
    parser.add_argument("--salida", type=Path, default=Path("build/operacion/resumen.json"))
    args = parser.parse_args()
    resumen = demo(Cola(args.db))
    args.salida.parent.mkdir(parents=True, exist_ok=True)
    args.salida.write_text(json.dumps(resumen, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({"modo": resumen["modo"], "recibos_simulados": resumen["recibos_simulados"],
                      "publicacion_real_habilitada": False, "salida": str(args.salida)}, ensure_ascii=False))
