"""Despacho reproducible de episodios con guiones y modelos científicos revisados."""
import argparse
from dataclasses import dataclass
import importlib
import json
from pathlib import Path
import subprocess
import sys

from src.produccion.validar import verificar_paquete
from src.voz.montaje import ejecutar

RAIZ = Path(__file__).resolve().parents[2]


@dataclass(frozen=True)
class Tema:
    episodio: str
    guion: str
    render: str
    semillas: str

    @property
    def video(self):
        return f"Intellecta_{self.episodio}_narrado.mp4"


CATALOGO = {
    "transformada_laplace": Tema("EP011", "episodes/EP011/versiones/v0.10/subtitles/guion.srt",
                                "src.produccion.temas.laplace_divulgacion", ",".join(["42"]*8)),
    "pendulo_invertido": Tema("EP001", "episodes/EP001/subtitles/subtitulos.srt",
                             "src.render", "44,42,42,42,42,42,44,43"),
    "rc_carga": Tema("EP002", "episodes/EP002/subtitles/guion.srt",
                     "src.produccion.temas.rc", "44,42,42,42,42,42,44,43"),
    "pendulo_pid": Tema("EP001", "episodes/EP001/versiones/v0.8/subtitles/guion.srt",
                         "src.produccion.temas.pid", ",".join(["42"]*12)),
    "circuitos_rc_rl_rlc": Tema("EP002", "episodes/EP002/versiones/v0.7/subtitles/guion.srt",
                              "src.produccion.temas.rlc", ",".join(["42"]*14)),
}


def tema_validado(clave):
    if clave not in CATALOGO:
        raise ValueError("Tema sin implementación científica revisada: no se generará un sustituto.")
    return CATALOGO[clave]


def montar_validar(clave, salida):
    tema = tema_validado(clave)
    salida = Path(salida).resolve()
    render = importlib.import_module(tema.render)
    ejecutar(salida / "seleccion", salida / "montaje", render, tema.video)
    resultado = verificar_paquete(salida, RAIZ / tema.guion, tema.video,
                                  tipo=f"validacion_software_{tema.episodio.lower()}", duracion_limites=(25, 120) if clave in ("pendulo_pid", "circuitos_rc_rl_rlc", "transformada_laplace") else (25, 55))
    resultado.update(tema=clave, episodio=tema.episodio, archivo=tema.video)
    (salida / "validacion.json").write_text(json.dumps(resultado, ensure_ascii=False, indent=2),
                                           encoding="utf-8")
    return resultado


def producir(clave, modelos, salida):
    tema = tema_validado(clave)
    modelos, salida = Path(modelos).resolve(), Path(salida).resolve()
    salida.mkdir(parents=True, exist_ok=False)
    base = ["--pesos", str(modelos / "model.gguf"), "--snac", str(modelos / "snac")]
    subprocess.run([sys.executable, "-m", "src.voz.orpheus", *base, "--srt",
                    str(RAIZ / tema.guion), "--salida", str(salida / "inicial"),
                    "--voz", "male", "--semillas", tema.semillas], cwd=RAIZ, check=True)
    subprocess.run([sys.executable, "-m", "src.voz.seleccion", *base, "--asr",
                    str(modelos / "whisper-small"), "--origen", str(salida / "inicial"),
                    "--salida", str(salida / "seleccion"), "--intentos", "3"], cwd=RAIZ, check=True)
    return montar_validar(clave, salida)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--tema", choices=CATALOGO, required=True)
    p.add_argument("--modelos", type=Path, required=True)
    p.add_argument("--salida", type=Path, required=True)
    args = p.parse_args()
    resultado = producir(args.tema, args.modelos, args.salida)
    print(json.dumps(resultado, ensure_ascii=False, indent=2))
    if not resultado["transcripcion_normalizada_pass"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
