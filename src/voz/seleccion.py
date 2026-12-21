"""Selección acotada de tomas mediante reconocimiento del texto, sin aprobar la voz."""
import argparse
import json
import shutil
from pathlib import Path

from .orpheus import Orpheus, REPO, SHA_MODELO, VOZ
from .qa_transcripcion import reconocer


def seleccionar(pesos, snac, asr, origen, salida, intentos=3):
    from faster_whisper import WhisperModel
    if not 1 <= intentos <= 5:
        raise ValueError("Límite de intentos inválido")
    salida.mkdir(parents=True, exist_ok=True)
    datos = json.loads((origen / "narracion.json").read_text(encoding="utf-8"))
    if datos.get("sha256_modelo") != SHA_MODELO:
        raise ValueError("Modelo distinto del piloto")
    reconocedor = WhisperModel(str(asr), device="cpu", compute_type="int8", cpu_threads=2)
    motor = None
    resultados, registros = [], []
    for i, toma in enumerate(datos["fragmentos"], 1):
        texto = toma["texto"]
        if toma.get("voz_solicitada") != VOZ:
            raise ValueError("La selección actual exige la voz masculina")
        original = origen / f"voz_{i:02}.wav"
        inicial = reconocer(reconocedor, original, texto)
        mejor = (inicial, toma, original)
        registro = [{"semilla": toma.get("semilla"), **inicial}]
        semillas = [s for s in (42, 43, 44, 45, 46, 47) if s != toma.get("semilla")]
        if inicial["ediciones"]:
            if motor is None:
                motor = Orpheus(pesos, snac)
            carpeta = salida / "alternativas"
            carpeta.mkdir(exist_ok=True)
            for semilla in semillas[:intentos]:
                candidato = carpeta / f"voz_{i:02}_s{semilla}.wav"
                try:
                    meta = motor.sintetizar(texto,candidato,semilla=semilla)
                    qa = reconocer(reconocedor,candidato,texto)
                except (RuntimeError, ValueError) as exc:
                    registro.append({"semilla": semilla, "error": str(exc)})
                    continue
                registro.append({"semilla": semilla, **qa})
                if qa["ediciones"] < mejor[0]["ediciones"]:
                    mejor = (qa, meta, candidato)
                if not qa["ediciones"]:
                    break
        qa, meta, path = mejor
        shutil.copyfile(path, salida / f"voz_{i:02}.wav")
        resultados.append(meta)
        registros.append({"indice": i, "tomas": registro,
                          "seleccion": {"semilla": meta.get("semilla"), **qa}})
        print(json.dumps(registros[-1],ensure_ascii=False),flush=True)
    total = sum(r["seleccion"]["palabras"] for r in registros)
    ediciones = sum(r["seleccion"]["ediciones"] for r in registros)
    (salida/"narracion.json").write_text(json.dumps(
        {"modelo": REPO, "sha256_modelo": SHA_MODELO, "fragmentos": resultados,
         "publicacion_permitida": False}, ensure_ascii=False,indent=2), encoding="utf-8")
    (salida/"seleccion.json").write_text(json.dumps(
        {"fragmentos": registros,"palabras": total, "ediciones": ediciones,
         "wer": ediciones/total,"acento_verificado": False,"publicacion_permitida": False},
        ensure_ascii=False,indent=2), encoding="utf-8")


if __name__ == "__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for nombre in ("pesos","snac","asr","origen","salida"):
        p.add_argument(f"--{nombre}",type=Path,required=True)
    p.add_argument("--intentos",type=int,default=3)
    a=p.parse_args()
    seleccionar(a.pesos,a.snac,a.asr,a.origen,a.salida,a.intentos)
