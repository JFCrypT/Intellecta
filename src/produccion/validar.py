"""Certifica únicamente aspectos técnicos de un render de prueba del software."""
import argparse
import hashlib
import json
import math
from pathlib import Path
import subprocess
import wave

from src.voz.montaje import marca
from src.voz.qa_transcripcion import distancia, normalizar


def leer_json(p):
    return json.loads(p.read_text(encoding="utf-8"))


def leer_srt(p):
    bloques = p.read_text(encoding="utf-8").strip().split("\n\n")
    salida = []
    for i, b in enumerate(bloques, 1):
        lineas = b.splitlines()
        if len(lineas) < 3 or lineas[0] != str(i):
            raise ValueError("Bloques SRT inválidos")
        partes = lineas[1].split(" --> ")
        if len(partes) != 2:
            raise ValueError("Intervalo SRT inválido")
        salida.append((partes[0], partes[1], " ".join(lineas[2:])))
    return salida


def exigir(condicion, motivo):
    if not condicion:
        raise ValueError(motivo)


def verificar_paquete(raiz, guion, nombre_video="Intellecta_EP001_narrado.mp4", tipo="validacion_software_ep001", duracion_limites=(25,55)):
    exigir(Path(nombre_video).name == nombre_video and nombre_video.endswith(".mp4"), "Nombre de archivo inválido")
    raiz, guion = Path(raiz), Path(guion)
    montaje = raiz / "montaje"
    seleccion = raiz / "seleccion"
    video = montaje / nombre_video
    originales = leer_srt(guion)
    srt = leer_srt(montaje / "subtitulos.srt")
    plan = leer_json(montaje / "sincronizacion.json")
    tomas = leer_json(seleccion / "narracion.json")["fragmentos"]
    control = leer_json(seleccion / "seleccion.json")
    registros = control["fragmentos"]
    exigir(len(originales) == len(srt) == len(plan) == len(tomas) == len(registros) > 0,
           "Número de fragmentos inconsistente")
    cursor = 0
    errores = palabras = 0
    for i, (original, subtitulo, tramo, toma, registro) in enumerate(
            zip(originales, srt, plan, tomas, registros), 1):
        a, b = tramo["inicio_cuadro"], tramo["fin_cuadro"]
        texto = original[2]
        exigir(tramo["indice"] == registro["indice"] == i, "Índice desordenado")
        exigir(texto == subtitulo[2] == tramo["texto"] == toma["texto"]
               == registro["seleccion"]["guion"], "Texto de la narración no coincide")
        exigir(toma["voz_solicitada"] == "male" and toma["fin_token"] is True,
               "La voz solicitada no corresponde o la síntesis está incompleta")
        exigir(type(a) is int and type(b) is int and a == cursor and b > a,
               "Cronograma discontinuo")
        inicio, fin = tramo["voz_inicio_s"], tramo["voz_fin_s"]
        exigir(math.isfinite(inicio) and math.isfinite(fin) and a/30 <= inicio < fin <= b/30,
               "Voz fuera del intervalo de subtítulos")
        exigir(subtitulo[:2] == (marca(round(a/30*1000)), marca(round(b/30*1000))),
               "Intervalo SRT no coincide")
        with wave.open(str(seleccion/f"voz_{i:02}.wav"), "rb") as w:
            exigir((w.getframerate(),w.getnchannels(),w.getsampwidth()) == (24000,1,2),
                   "Formato WAV inesperado")
            exigir(abs(w.getnframes()/24000-(fin-inicio)) < 1/24000 + 1e-9,
                   "Duración de toma no coincide")
        ref = normalizar(texto)
        medido = distancia(ref, normalizar(registro["seleccion"]["reconocido"]))
        exigir(registro["seleccion"]["ediciones"] == medido
               and registro["seleccion"]["palabras"] == len(ref), "ASR inconsistente")
        palabras += len(ref)
        errores += medido
        cursor = b
    exigir(palabras > 0 and control["palabras"] == palabras and control["ediciones"] == errores
           and math.isclose(control["wer"], errores/palabras), "Resumen ASR inconsistente")
    probe = json.loads(subprocess.check_output(["ffprobe","-v","error","-show_streams",
                                               "-show_format","-of","json",str(video)]))
    visual = [x for x in probe["streams"] if x["codec_type"] == "video"]
    audio = [x for x in probe["streams"] if x["codec_type"] == "audio"]
    exigir(len(visual) == len(audio) == 1, "Cantidad de streams inesperada")
    v, a = visual[0], audio[0]
    exigir((v["width"],v["height"],v["r_frame_rate"],v["codec_name"],v["pix_fmt"])
           == (1080,1920,"30/1","h264","yuv420p"), "Formato visual inválido")
    exigir(a["codec_name"] == "aac" and int(a["sample_rate"]) == 48000, "Formato sonoro inválido")
    duracion = float(probe["format"]["duration"])
    exigir(int(v["nb_frames"]) == cursor and abs(duracion-cursor/30) <= .07,
           "Duración del video no coincide con el plan")
    exigir(duracion_limites[0] <= duracion <= duracion_limites[1], "Duración fuera del intervalo del caso de prueba")
    subprocess.run(["ffmpeg","-v","error","-xerror","-i",str(video),"-f","null","-"],check=True)
    with video.open("rb") as f:
        sha = hashlib.file_digest(f,"sha256").hexdigest()
    return {"tipo":tipo,"estado":"cuarentena",
            "video_sha256":sha,"bytes":video.stat().st_size,"duracion_s":duracion,
            "fotogramas":cursor,"palabras_asr":palabras,"ediciones_asr":errores,
            "wer_normalizado":errores/palabras,
            "formato_pass":True,"sincronizacion_pass":True,"decodificacion_pass":True,
            "transcripcion_normalizada_pass":errores==0,
            "voz_solicitada":"male","acento_verificado":False,"licencia_comercial_verificada":False,
            "umbral_visual_aprobado":False,"publicacion_permitida":False}


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--raiz", type=Path, required=True)
    p.add_argument("--guion", type=Path, default=Path("episodes/EP001/subtitles/subtitulos.srt"))
    p.add_argument("--informe",type=Path,required=True)
    args=p.parse_args()
    args.informe.parent.mkdir(parents=True,exist_ok=True)
    try:
        resultado=verificar_paquete(args.raiz,args.guion)
    except (ValueError,KeyError,TypeError,OSError,subprocess.CalledProcessError) as e:
        args.informe.write_text(json.dumps({"estado":"cuarentena","error":str(e),
                                           "publicacion_permitida":False},ensure_ascii=False,indent=2))
        raise
    args.informe.write_text(json.dumps(resultado,ensure_ascii=False,indent=2),encoding="utf-8")
    print(json.dumps(resultado,ensure_ascii=False,indent=2),flush=True)
    if not resultado["transcripcion_normalizada_pass"]:
        raise SystemExit(1)


if __name__=="__main__":
    main()
