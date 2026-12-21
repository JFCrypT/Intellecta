"""Verifica coincidencia aproximada del guion con ASR remoto en el mismo servidor."""
import argparse
import json
import re
import unicodedata
import wave
from pathlib import Path

import numpy as np


def _entero_es(n):
    unidades = ("cero","uno","dos","tres","cuatro","cinco","seis","siete","ocho","nueve",
                "diez","once","doce","trece","catorce","quince","dieciseis","diecisiete",
                "dieciocho","diecinueve","veinte","veintiuno","veintidos","veintitres",
                "veinticuatro","veinticinco","veintiseis","veintisiete","veintiocho","veintinueve")
    if n < 30:
        return unidades[n]
    if n == 100:
        return "cien"
    decenas = ("","","","treinta","cuarenta","cincuenta","sesenta","setenta","ochenta","noventa")
    d, u = divmod(n, 10)
    return decenas[d] + (" y " + unidades[u] if u else "")


def normalizar(s):
    # ASR puede escribir porcentajes enteros como cifras o palabras. No se
    # alteran decimales, valores fuera del intervalo ni otros números.
    def porcentaje(m):
        n = int(m.group(1))
        return _entero_es(n) + " por ciento" if n <= 100 else m.group(0)
    s = re.sub(r"(?<![\w.,-])(\d{1,3})\s*%", porcentaje, s)
    plano = "".join(c for c in unicodedata.normalize("NFKD", s.lower())
                    if not unicodedata.combining(c))
    return re.findall(r"\w+", plano)


def distancia(a, b):
    fila = list(range(len(b)+1))
    for i, x in enumerate(a, 1):
        nueva = [i] + [0]*len(b)
        for j, y in enumerate(b, 1):
            nueva[j] = min(fila[j]+1, nueva[j-1]+1, fila[j-1]+(x != y))
        fila = nueva
    return fila[-1]


def reconocer(modelo, path, texto):
    with wave.open(str(path), "rb") as w:
        if (w.getnchannels(), w.getsampwidth(), w.getframerate()) != (1, 2, 24000):
            raise ValueError("Formato de entrada no válido.")
        audio = np.frombuffer(w.readframes(w.getnframes()), dtype="<i2").astype(np.float32)/32768
    # Remuestreo de control 24 kHz a 16 kHz; no altera el archivo de producción.
    audio = np.interp(np.arange(int(len(audio)*2/3))*1.5,
                     np.arange(len(audio)), audio).astype(np.float32)
    segmentos, _ = modelo.transcribe(audio, language="es", beam_size=5,
                                    condition_on_previous_text=False)
    reconocido = " ".join(s.text.strip() for s in segmentos)
    referencia = normalizar(texto)
    return {"guion": texto, "reconocido": reconocido,
            "ediciones": distancia(referencia, normalizar(reconocido)),
            "palabras": len(referencia)}


def evaluar(modelo, voces, guion):
    from faster_whisper import WhisperModel
    motor = WhisperModel(str(modelo), device="cpu", compute_type="int8", cpu_threads=4)
    datos = json.loads(Path(guion).read_text(encoding="utf-8"))
    registros = []
    for i,d in enumerate(datos["fragmentos"], 1):
        row = {"indice": i, **reconocer(motor, Path(voces)/f"voz_{i:02}.wav", d["texto"])}
        registros.append(row)
        print(json.dumps(row, ensure_ascii=False), flush=True)
    return {"modelo_asr": str(modelo), "fragmentos": registros,
            "wer": sum(r["ediciones"] for r in registros)/sum(r["palabras"] for r in registros),
            "acento_verificado": False, "human_review_required": True,
            "publicacion_permitida": False}


if __name__ == "__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--modelo", type=Path, required=True)
    p.add_argument("--voces", type=Path, required=True)
    p.add_argument("--guion", type=Path, required=True)
    p.add_argument("--salida", type=Path, required=True)
    a=p.parse_args()
    a.salida.write_text(json.dumps(evaluar(a.modelo,a.voces,a.guion),
                                   ensure_ascii=False,indent=2), encoding="utf-8")
