"""Síntesis experimental rioplatense en CPU remota, sin clonación."""
import argparse
import hashlib
import json
import math
import os
import time
import wave
from pathlib import Path

REPO = "mradermacher/Llama-3.2-3B-Orpheus-Rioplatense-1795-GGUF"
ARCHIVO = "Llama-3.2-3B-Orpheus-Rioplatense-1795.Q4_K_M.gguf"
SHA_MODELO = "21f2e560a03a4ced4465b35aeb17ce79213ed0877eaf7b9e3999e8293153a63e"
SHA_SNAC = "4b8164cc6606bfa627f1a784734c1e539891518f1191ed9194fe1e3b9b4bff40"
BASE, RANGO, FIN = 128266, 4096, 128258
TASA = 24000
VOZ = "male"
MUESTRA = "¿Cómo evitás que este péndulo se caiga? Mirá cómo el ángulo converge hacia cero."


def verificar_hash(ruta, esperado):
    with Path(ruta).open("rb") as f:
        real = hashlib.file_digest(f, "sha256").hexdigest()
    if real != esperado:
        raise ValueError("Hash incorrecto: " + str(ruta))


def distribuir(tokens):
    """Desentrelaza las siete posiciones SNAC en tres codebooks."""
    if not tokens or len(tokens) % 7:
        raise ValueError(f"Secuencia SNAC incompleta: {len(tokens)} tokens")
    capas = [[], [], []]
    destino = [0, 1, 2, 2, 1, 2, 2]
    for i, token in enumerate(tokens):
        slot = i % 7
        codigo = token - BASE - RANGO * slot
        if not 0 <= codigo < RANGO:
            raise ValueError(f"Código inválido en posición {i}: {token}")
        capas[destino[slot]].append(codigo)
    return capas


def recortar_silencio(datos, tasa=TASA):
    import numpy as np
    # Detecta actividad en ventanas de 20 ms y conserva margen de 80 ms.
    ventana = tasa // 50
    n = len(datos) // ventana
    if not n:
        raise ValueError("Audio demasiado corto.")
    rms = np.sqrt(np.mean(datos[:n * ventana].reshape(n, ventana) ** 2, axis=1))
    umbral = max(0.001, float(rms.max()) * 0.025)
    activos = np.flatnonzero(rms >= umbral)
    if not len(activos):
        raise ValueError("Audio sin actividad vocal.")
    inicio = max(0, int(activos[0]) * ventana - tasa * 80 // 1000)
    final = min(len(datos), (int(activos[-1]) + 1) * ventana + tasa * 80 // 1000)
    return datos[inicio:final]


class Orpheus:
    def __init__(self, pesos, snac_dir, hilos=None):
        import torch
        from llama_cpp import Llama
        from snac import SNAC
        self.torch = torch
        disponibles = len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else (os.cpu_count() or 1)
        limite = int(os.environ.get("INTELLECTA_HILOS", "8"))
        if limite < 1 or (hilos is not None and hilos < 1):
            raise ValueError("Límite de hilos inválido")
        hilos = min(hilos or limite, limite, disponibles)
        torch.set_num_threads(hilos)
        verificar_hash(pesos, SHA_MODELO)
        verificar_hash(Path(snac_dir) / "pytorch_model.bin", SHA_SNAC)
        self.llm = Llama(model_path=str(pesos), n_ctx=2048, n_threads=hilos,
                         n_threads_batch=hilos, n_gpu_layers=0, seed=42, verbose=False)
        self.codec = SNAC.from_config(str(Path(snac_dir) / "config.json"))
        state = torch.load(Path(snac_dir) / "pytorch_model.bin",
                           map_location="cpu", weights_only=True)
        self.codec.load_state_dict(state)
        self.codec.eval()

    def sintetizar(self, texto, destino, max_tokens=1050, semilla=42, voz=VOZ):
        import numpy as np
        from llama_cpp import LogitsProcessorList
        inicio = time.monotonic()
        if voz not in ("male", "female"):
            raise ValueError("Solo se admiten identificadores del piloto, sin clonación.")
        if not texto.strip() or len(texto) > 200:
            raise ValueError("Usar una frase corta (1 a 200 caracteres).")
        texto_ids = self.llm.tokenize(f"{voz}: {texto}".encode("utf-8"), add_bos=True)
        prompt = [128259, *texto_ids, 128009, 128260, 128261, 128257]
        tokens = []
        terminado = False

        def restringir(_ids, scores):
            # Una posición distinta corresponde a cada una de las siete bandas.
            slot = len(tokens) % 7
            lo = BASE + RANGO * slot
            hi = lo + RANGO
            out = np.full_like(scores, -np.inf)
            out[lo:hi] = scores[lo:hi]
            # Fin de audio permitido únicamente entre grupos completos.
            if slot == 0 and len(tokens) >= 7 * 4:
                out[FIN] = scores[FIN]
            return out

        self.llm.set_seed(semilla)
        generador = self.llm.generate(
            prompt, top_k=40, top_p=.9, temp=.5, repeat_penalty=1.1,
            logits_processor=LogitsProcessorList([restringir]), reset=True
        )
        try:
            for token in generador:
                if token == FIN:
                    terminado = True
                    break
                tokens.append(int(token))
                if len(tokens) >= max_tokens:
                    break
        finally:
            generador.close()
        if not terminado:
            raise RuntimeError(f"No se obtuvo el fin de la frase ({len(tokens)} tokens).")
        capas = distribuir(tokens)
        codes = [self.torch.tensor([c], dtype=self.torch.long) for c in capas]
        self.torch.manual_seed(semilla)
        with self.torch.inference_mode():
            forma = self.codec.decode(codes).squeeze().cpu().numpy()
        if not np.isfinite(forma).all():
            raise ValueError("Audio con valores no finitos.")
        forma = recortar_silencio(forma)
        pico = float(np.max(abs(forma)))
        if not math.isfinite(pico) or pico < 0.001:
            raise ValueError("Audio no válido.")
        forma = forma * (0.90 / pico)
        destino = Path(destino)
        destino.parent.mkdir(parents=True, exist_ok=True)
        with wave.open(str(destino), "wb") as wav:
            wav.setnchannels(1)
            wav.setsampwidth(2)
            wav.setframerate(TASA)
            wav.writeframes((np.clip(forma, -1, 1) * 32767).astype("<i2").tobytes())
        resultado = {
            "texto": texto, "voz_solicitada": voz, "semilla": semilla, "tokens": len(tokens),
            "duracion_s": len(forma) / TASA,
            "tiempo_s": round(time.monotonic() - inicio, 3),
            "pico": float(np.max(abs(forma))), "fin_token": terminado,
            "publicacion_permitida": False
        }
        print(json.dumps(resultado, ensure_ascii=False), flush=True)
        return resultado


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pesos", type=Path, required=True)
    parser.add_argument("--snac", type=Path, required=True)
    parser.add_argument("--salida", type=Path, required=True)
    parser.add_argument("--srt", type=Path, help="Generar una frase por bloque de subtítulo.")
    parser.add_argument("--hilos", type=int)
    parser.add_argument("--voz", choices=("male", "female"), default=VOZ,
                        help="male: candidato actual; female: reproducción histórica v0.2.")
    parser.add_argument("--semillas", help="Una semilla por frase, separadas por coma.")
    args = parser.parse_args()
    motor = Orpheus(args.pesos, args.snac, args.hilos)
    args.salida.mkdir(parents=True, exist_ok=True)
    if args.srt:
        bloques = args.srt.read_text(encoding="utf-8").strip().split("\n\n")
        textos = [" ".join(b.splitlines()[2:]) for b in bloques]
    else:
        textos = [MUESTRA]
    semillas = [int(x) for x in args.semillas.split(",")] if args.semillas else [42] * len(textos)
    if len(semillas) != len(textos):
        parser.error("La cantidad de semillas debe coincidir con la cantidad de frases.")
    resultados = []
    for i, texto in enumerate(textos, 1):
        r = motor.sintetizar(texto, args.salida / f"voz_{i:02d}.wav", semilla=semillas[i-1], voz=args.voz)
        resultados.append(r)
        (args.salida / "narracion.json").write_text(json.dumps(
            {"modelo": REPO, "sha256_modelo": SHA_MODELO, "fragmentos": resultados,
             "publicacion_permitida": False}, ensure_ascii=False, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()

