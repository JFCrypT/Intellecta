"""Contrasta un video ya exportado con su plan de sincronización, sin aprobarlo."""
import argparse
from fractions import Fraction
import json
import math
from pathlib import Path
import re
import subprocess
import unicodedata

import numpy as np
from scipy.signal import resample_poly

from src.voz.qa_transcripcion import distancia


SR = 16000
PCM_SR = 48000


def palabras(texto):
    """Normalización del contraste EP001: NFKD, minúsculas, [a-z0-9]+."""
    plano = "".join(c for c in unicodedata.normalize("NFKD", texto.lower())
                    if not unicodedata.combining(c))
    return re.findall(r"[a-z0-9]+", plano)


def _entero(valor):
    return type(valor) is int


def _segundo(valor):
    return type(valor) in (int, float) and math.isfinite(valor)


def validar_plan(plan, fps, cuadros_video=None):
    """Comprueba índices, continuidad, texto y ubicación de la voz."""
    if fps <= 0 or not isinstance(plan, list) or not plan:
        raise ValueError("Se requiere un plan no vacío y FPS positivos.")
    cursor = 0
    for i, fila in enumerate(plan, 1):
        if not isinstance(fila, dict) or not _entero(fila.get("indice")) or fila["indice"] != i:
            raise ValueError(f"Índice inválido en la escena {i}.")
        a, b = fila.get("inicio_cuadro"), fila.get("fin_cuadro")
        if not _entero(a) or not _entero(b) or a != cursor or b <= a:
            raise ValueError(f"Cuadros no consecutivos o intervalo vacío en escena {i}.")
        texto = fila.get("texto")
        if not isinstance(texto, str) or not palabras(texto):
            raise ValueError(f"El guion de la escena {i} está vacío o no es texto.")
        v, w = fila.get("voz_inicio_s"), fila.get("voz_fin_s")
        if (not (_segundo(v) and _segundo(w)) or not
                (float(a / fps) - 1e-6 <= v < w <= float(b / fps) + 1e-6)):
            raise ValueError(f"La voz no está dentro de escena {i}.")
        cursor = b
    if cuadros_video is not None and cursor != cuadros_video:
        raise ValueError("La cantidad de cuadros del video no coincide con el plan.")
    return plan


def abrir_video(video):
    datos = subprocess.check_output([
        "ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
        "stream=avg_frame_rate,r_frame_rate,nb_frames", "-of", "json", str(video),
    ])
    streams = json.loads(datos).get("streams", [])
    if not streams:
        raise ValueError("El archivo no contiene un stream de video.")
    v = streams[0]
    fps = Fraction(v.get("r_frame_rate", "0"))
    media = v.get("avg_frame_rate", "0")
    if fps <= 0 or (media not in ("0/0", "0", "N/A") and Fraction(media) != fps):
        raise ValueError("Se requiere video con frecuencia de cuadro constante.")
    cuadros = v.get("nb_frames", "")
    return fps, int(cuadros) if str(cuadros).isdigit() else None


def decodificar(video):
    PCM = subprocess.check_output([
        "ffmpeg", "-v", "error", "-xerror", "-i", str(video), "-map", "0:a:0",
        "-vn", "-ac", "1", "-ar", str(PCM_SR), "-c:a", "pcm_s16le", "-f", "s16le", "-",
    ])
    audio = np.frombuffer(PCM, dtype="<i2").astype(np.float32) / 32768
    if not audio.size:
        raise ValueError("No se pudo decodificar ningún audio.")
    return resample_poly(audio, 1, 3).astype(np.float32)


def evaluar(modelo, audio, plan, fps, *, escenas=None, recorte_voz=False):
    validar_plan(plan, fps)
    if audio.ndim != 1 or not len(audio) or not np.isfinite(audio).all():
        raise ValueError("Se requiere audio mono decodificado y finito.")
    n = len(plan)
    ids = list(range(1, n + 1)) if escenas is None else list(escenas)
    if not ids or any(not _entero(i) or not 1 <= i <= n for i in ids) or len(set(ids)) != len(ids):
        raise ValueError("La selección de escenas debe contener índices únicos del plan.")
    if abs(len(audio) / SR - float(plan[-1]["fin_cuadro"] / fps)) > max(.12, 1 / fps):
        raise ValueError("Duración del audio decodificado incompatible con las escenas.")
    registros = []
    for i in ids:
        fila = plan[i - 1]
        ini = fila["voz_inicio_s"] - .1 if recorte_voz else fila["inicio_cuadro"] / fps
        fin = fila["voz_fin_s"] + .15 if recorte_voz else fila["fin_cuadro"] / fps
        a, b = max(0, round(ini * SR)), min(len(audio), round(fin * SR))
        if b <= a:
            raise ValueError(f"El recorte de la escena {i} no contiene muestras.")
        segmentos, _ = modelo.transcribe(audio[a:b], language="es", beam_size=5,
                                         condition_on_previous_text=False, vad_filter=False)
        texto = fila["texto"]
        salida = " ".join(s.text.strip() for s in segmentos)
        ref, asr = palabras(texto), palabras(salida)
        cadena_ref, cadena_asr = "".join(ref), "".join(asr)
        registros.append({
            "indice": i, "guion": texto, "reconocido": salida,
            "palabras": len(ref), "ediciones": distancia(ref, asr),
            "caracteres_guion_sin_espacios": len(cadena_ref),
            "ediciones_caracteres_sin_espacios": distancia(cadena_ref, cadena_asr),
            "coincide_secuencia_sin_espacios": cadena_ref == cadena_asr,
        })
    total = sum(r["palabras"] for r in registros)
    edits = sum(r["ediciones"] for r in registros)
    return {
        "entrada": "Audio de video final decodificado a PCM",
        "modo": "voz con márgenes 0,10 s / 0,15 s" if recorte_voz else "escena completa",
        "normalizacion": "NFKD, minúsculas y tokens [a-z0-9]+",
        "total_palabras": total, "ediciones": edits, "wer_normalizado": edits / total,
        "escenas_exactas_por_palabras": sum(r["ediciones"] == 0 for r in registros),
        "total_caracteres_normalizados_sin_espacios": sum(r["caracteres_guion_sin_espacios"] for r in registros),
        "ediciones_caracteres_sin_espacios": sum(r["ediciones_caracteres_sin_espacios"] for r in registros),
        "escenas_coincidencia_caracteres_sin_espacios": sum(r["coincide_secuencia_sin_espacios"] for r in registros),
        "escenas": registros,
        "requiere_revision_perceptiva": True,
        "publicacion_permitida": False,
    }


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--video", type=Path, required=True, help="MP4 de revisión, con stream de audio")
    p.add_argument("--plan", type=Path, required=True, help="sincronizacion.json del mismo montaje")
    p.add_argument("--modelo", type=Path, required=True, help="snapshot local CTranslate2 de faster-whisper")
    p.add_argument("--revision", help="revisión del snapshot local; etiqueta informativa, no la verifica")
    p.add_argument("--escena", type=int, action="append", help="repetir para elegir varias escenas")
    p.add_argument("--recorte-voz", action="store_true")
    p.add_argument("--salida", type=Path, help="JSON nuevo; por defecto, salida de texto")
    args = p.parse_args(argv)
    try:
        if args.salida is not None and args.salida.exists():
            raise ValueError("La salida debe ser un archivo nuevo.")
        if not args.modelo.is_dir():
            raise ValueError("El snapshot del modelo debe existir localmente.")
        video = args.video.resolve(strict=True)
        if not video.is_file():
            raise ValueError("Se requiere un archivo de video local.")
        fps, cuadros = abrir_video(video)
        plan = validar_plan(json.loads(args.plan.read_text(encoding="utf-8")), fps, cuadros)
        if args.escena is not None and (len(set(args.escena)) != len(args.escena) or
                any(i < 1 or i > len(plan) for i in args.escena)):
            raise ValueError("La selección de escenas debe contener índices únicos del plan.")
        from faster_whisper import WhisperModel
        motor = WhisperModel(str(args.modelo.resolve()), device="cpu", compute_type="int8",
                             cpu_threads=4, local_files_only=True)
        informe = evaluar(motor, decodificar(video), plan, fps, escenas=args.escena,
                           recorte_voz=args.recorte_voz)
        informe["revision_modelo_declarada"] = args.revision
        texto = json.dumps(informe, ensure_ascii=False, indent=2) + "\n"
        if args.salida is None:
            print(texto, end="")
        else:
            with args.salida.open("x", encoding="utf-8") as salida:
                salida.write(texto)
    except (OSError, ValueError, ZeroDivisionError, subprocess.SubprocessError) as exc:
        p.error(str(exc))


if __name__ == "__main__":
    main()
