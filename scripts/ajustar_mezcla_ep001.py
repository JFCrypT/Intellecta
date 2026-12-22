"""Remonta la mezcla de EP001 desde los stems PCM sin volver a codificar imagen."""
import argparse
from fractions import Fraction
from hashlib import file_digest
import json
from math import isfinite
import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

import numpy as np

from src.voz.montaje import SR, escribir_wav, leer_wav


GANANCIA_MUSICA_APROBADA = 0.87
OBJETIVO_PICO_DBTP = -2.0


def atenuar_mezcla(voz, fondo, ganancia_musica):
    voz = np.asarray(voz, dtype=np.float32)
    fondo = np.asarray(fondo, dtype=np.float32)
    if voz.ndim != 1 or not voz.size or voz.shape != fondo.shape:
        raise ValueError("La voz y la música deben ser mono y tener igual longitud.")
    if not np.isfinite(voz).all() or not np.isfinite(fondo).all():
        raise ValueError("Los stems no pueden contener muestras no finitas.")
    if not isfinite(ganancia_musica) or not 0 < ganancia_musica <= 1:
        raise ValueError("La ganancia de música debe ser mayor que 0 y como máximo 1.")
    musica = fondo * ganancia_musica
    mezcla = voz + musica
    pico = float(np.max(np.abs(mezcla)))
    escala = min(1.0, .88 / max(pico, 1e-9))
    return (mezcla * escala).astype(np.float32), (musica * escala).astype(np.float32), escala


def comando_ffmpeg(video, wav, salida, objetivo_pico_dbtp):
    if not isfinite(objetivo_pico_dbtp) or not -9 <= objetivo_pico_dbtp <= 0:
        raise ValueError("El objetivo de pico verdadero debe estar entre -9 y 0 dBTP.")
    filtro = f"loudnorm=I=-16:TP={objetivo_pico_dbtp}:LRA=7"
    return ["ffmpeg", "-v", "error", "-n", "-i", str(video), "-i", str(wav),
            "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy", "-af", filtro,
            "-ar", "48000", "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart",
            "-shortest", str(salida)]


def _inspeccionar(video):
    datos = subprocess.check_output([
        "ffprobe", "-v", "error", "-show_streams", "-of", "json", str(video),
    ])
    streams = json.loads(datos)["streams"]
    imagen = next((s for s in streams if s["codec_type"] == "video"), None)
    audio = next((s for s in streams if s["codec_type"] == "audio"), None)
    if imagen is None or imagen["codec_name"] != "h264":
        raise ValueError("Se requiere un video fuente H.264.")
    try:
        cuadros = int(imagen["nb_frames"])
        fps = Fraction(imagen["r_frame_rate"])
    except (KeyError, ValueError, ZeroDivisionError):
        raise ValueError("El MP4 debe informar los cuadros y la frecuencia.") from None
    if cuadros < 1 or fps <= 0:
        raise ValueError("El flujo de video debe tener cuadros y frecuencia positivos.")
    return (cuadros, fps, imagen["width"], imagen["height"]), audio


def remasterizar(video, ruta_voz, ruta_fondo, salida, *, ganancia_musica, objetivo_pico_dbtp):
    salida = salida.absolute()
    if salida.suffix.lower() != ".mp4" or salida.exists():
        raise ValueError("La salida debe ser un archivo MP4 nuevo.")
    config_original, _ = _inspeccionar(video)
    cuadros, fps, _, _ = config_original
    voz, fondo = leer_wav(ruta_voz), leer_wav(ruta_fondo)
    mezcla, _, escala = atenuar_mezcla(voz, fondo, ganancia_musica)
    if abs(len(mezcla) / SR - float(cuadros / fps)) > 1 / fps:
        raise ValueError("La duración de los stems no coincide con el video.")
    with TemporaryDirectory(prefix=".ep001-mezcla-", dir=salida.parent) as temporal:
        wav = Path(temporal) / "mezcla_atenuada.wav"
        mp4 = Path(temporal) / salida.name
        escribir_wav(wav, mezcla)
        subprocess.run(comando_ffmpeg(video, wav, mp4, objetivo_pico_dbtp), check=True)
        config_salida, audio = _inspeccionar(mp4)
        if config_salida != config_original or not audio or audio["codec_name"] != "aac":
            raise ValueError("El MP4 resultante no conservó el flujo de video esperado o no tiene AAC.")
        subprocess.run(["ffmpeg", "-v", "error", "-xerror", "-i", str(mp4),
                        "-f", "null", "-"], check=True)
        with mp4.open("rb") as archivo:
            sha256 = file_digest(archivo, "sha256").hexdigest()
        # En el mismo sistema de archivos; falla sin sobrescribir ante una carrera.
        os.link(mp4, salida)
    return {"sha256": sha256, "ganancia_musica": ganancia_musica,
            "objetivo_pico_dbtp": objetivo_pico_dbtp, "escala_pcm_comun": escala,
            "decodificacion_verificada": True}


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--video", type=Path, required=True, help="revisión Newer Wave original")
    p.add_argument("--voz", type=Path, required=True, help="narracion.wav PCM mono 24 kHz")
    p.add_argument("--musica", type=Path, required=True, help="musica.wav de la revisión original")
    p.add_argument("--salida", type=Path, required=True, help="MP4 nuevo, en una carpeta existente")
    p.add_argument("--ganancia-musica", type=float, default=GANANCIA_MUSICA_APROBADA)
    p.add_argument("--objetivo-pico-dbtp", type=float, default=OBJETIVO_PICO_DBTP)
    args = p.parse_args(argv)
    try:
        informe = remasterizar(args.video, args.voz, args.musica, args.salida,
                               ganancia_musica=args.ganancia_musica,
                               objetivo_pico_dbtp=args.objetivo_pico_dbtp)
    except (OSError, ValueError, subprocess.SubprocessError) as exc:
        p.error(str(exc))
    print(json.dumps(informe, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
