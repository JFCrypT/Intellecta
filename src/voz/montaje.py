"""Monta episodios con las frases reales y vuelve a muestrear la simulación a 30 fps."""
import argparse
import json
import math
import subprocess
import time
import wave
from pathlib import Path

import numpy as np

FPS, SR = 30, 24000


def marca(ms):
    h, r = divmod(ms, 3600000)
    m, r = divmod(r, 60000)
    s, ms = divmod(r, 1000)
    return f"{h:02}:{m:02}:{s:02},{ms:03}"


def leer_wav(path):
    with wave.open(str(path), "rb") as f:
        if (f.getnchannels(), f.getsampwidth(), f.getframerate()) != (1, 2, SR):
            raise ValueError("Se requiere WAV PCM mono de 24 kHz y 16 bits.")
        return np.frombuffer(f.readframes(f.getnframes()), dtype="<i2").astype(np.float32) / 32768


def escribir_wav(path, audio):
    with wave.open(str(path), "wb") as f:
        f.setnchannels(1)
        f.setsampwidth(2)
        f.setframerate(SR)
        f.writeframes((np.clip(audio, -1, 1) * 32767).astype("<i2").tobytes())


def planificar(cues, voces, minimo_escena=0):
    if len(cues) != len(voces):
        raise ValueError("Cantidad de frases no coincide con el guion.")
    plan, pistas = [], []
    cursor = 0
    for i, ((a, b, texto), voz) in enumerate(zip(cues, voces), 1):
        if not len(voz) or not np.isfinite(voz).all():
            raise ValueError(f"Frase {i} inválida.")
        rms = float(np.sqrt(np.mean(voz ** 2)))
        pico = float(np.max(abs(voz)))
        if rms < .001 or pico < .001:
            raise ValueError(f"Frase {i} silenciosa.")
        # Ajustar volumen por frase sin recortar picos.
        voz = voz * min(.115 / rms, .82 / pico)
        antes = round(.12 * SR)
        n = max(math.ceil((len(voz) + antes + .23 * SR) / (SR / FPS)), math.ceil(minimo_escena * FPS), 1)
        bloque = np.zeros(n * (SR // FPS), dtype=np.float32)
        bloque[antes:antes+len(voz)] = voz
        plan.append({"indice": i, "original_inicio_s": a, "original_fin_s": b,
                     "inicio_cuadro": cursor, "fin_cuadro": cursor+n,
                     "voz_inicio_s": cursor/FPS + antes/SR,
                     "voz_fin_s": cursor/FPS + (antes+len(voz))/SR,
                     "texto": texto})
        pistas.append(bloque)
        cursor += n
    if cursor < 25 * FPS:
        faltan = 25 * FPS - cursor
        pistas[-1] = np.pad(pistas[-1], (0, faltan * (SR//FPS)))
        plan[-1]["fin_cuadro"] += faltan
    return plan, np.concatenate(pistas)


def ejecutar(voces_dir, salida, render=None, nombre_video="Intellecta_EP001_narrado.mp4", pista_musical=None, inicio_musica_s=0.):
    if render is None:
        from src import render
    if Path(nombre_video).name != nombre_video or not nombre_video.endswith(".mp4"):
        raise ValueError("Nombre de archivo inválido")

    inicio = time.monotonic()
    salida.mkdir(parents=True, exist_ok=True)
    voces = [leer_wav(voces_dir / f"voz_{i:02}.wav")
             for i in range(1, len(render.CUES) + 1)]
    plan, narracion = planificar(render.CUES, voces, getattr(render, "MINIMO_ESCENA", 0))
    escribir_wav(salida / "narracion.wav", narracion)
    total = plan[-1]["fin_cuadro"] / FPS
    from src.audio.musica import mezclar
    pista = None
    if pista_musical is not None:
        datos = subprocess.check_output(["ffmpeg", "-v", "error", "-ss", str(inicio_musica_s),
            "-i", str(pista_musical), "-t", str(total), "-vn", "-ac", "1", "-ar", str(SR),
            "-f", "f32le", "-"])
        pista = np.frombuffer(datos, dtype="<f4")[:len(narracion)]
        if len(pista) < len(narracion):
            faltan = len(narracion)-len(pista)
            if faltan > SR // 30:
                raise ValueError("La pista musical termina antes que el video.")
            pista = np.pad(pista, (0, faltan))
    mezcla, fondo = mezclar(narracion, SR, pista)
    escribir_wav(salida / "musica.wav", fondo)
    escribir_wav(salida / "mezcla.wav", mezcla)
    if float(np.max(abs(mezcla))) >= 1:
        raise ValueError("La mezcla presenta saturación.")
    srt = []
    for item in plan:
        a = round(item["inicio_cuadro"] / FPS * 1000)
        # El bloque permanece hasta el cambio de escena, siempre contiene la frase.
        b = round(item["fin_cuadro"] / FPS * 1000)
        srt.append(f"{item['indice']}\n{marca(a)} --> {marca(b)}\n{item['texto']}")
    (salida / "subtitulos.srt").write_text("\n\n".join(srt) + "\n", encoding="utf-8")
    (salida / "sincronizacion.json").write_text(json.dumps(plan, ensure_ascii=False, indent=2), encoding="utf-8")

    mp4 = salida / nombre_video
    cmd = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-y",
           "-f", "rawvideo", "-pixel_format", "rgb24", "-video_size", f"{render.W}x{render.H}",
           "-framerate", str(FPS), "-i", "-", "-i", str(salida / "mezcla.wav"),
           "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p",
           "-threads", "4", "-af", "loudnorm=I=-16:TP=-1.5:LRA=7", "-ar", "48000",
           "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", "-shortest", str(mp4)]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    try:
        for item in plan:
            n = item["fin_cuadro"] - item["inicio_cuadro"]
            a, b = item["original_inicio_s"], item["original_fin_s"]
            for j in range(n):
                p.stdin.write(render.frame(a + (b-a) * j/n).tobytes())
        p.stdin.close()
        if p.wait():
            raise RuntimeError("Error FFmpeg.")
    except BaseException:
        p.kill()
        p.wait()
        raise
    pr = subprocess.check_output(["ffprobe", "-v", "error", "-show_format", "-show_streams", "-of", "json", str(mp4)])
    (salida / "ffprobe.json").write_bytes(pr)
    data = json.loads(pr)
    v = next(s for s in data["streams"] if s["codec_type"] == "video")
    a = next(s for s in data["streams"] if s["codec_type"] == "audio")
    assert (v["width"], v["height"], v["codec_name"], v["r_frame_rate"]) == (1080, 1920, "h264", "30/1")
    assert a["codec_name"] == "aac"
    assert int(v["nb_frames"]) == plan[-1]["fin_cuadro"]
    subprocess.run(["ffmpeg", "-v", "error", "-xerror", "-i", str(mp4), "-f", "null", "-"], check=True)
    print(json.dumps({"duracion_s": total, "cuadros": int(v["nb_frames"]),
                      "render_s": round(time.monotonic()-inicio, 3), "decodificacion": True,
                      "publicacion_permitida": False}, indent=2), flush=True)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--voces", type=Path, required=True)
    p.add_argument("--salida", type=Path, required=True)
    args = p.parse_args()
    ejecutar(args.voces, args.salida)
