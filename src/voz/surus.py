"""Cliente de prueba de voz sintética remota. No realiza inferencia local."""
import argparse
import base64
import binascii
import io
import json
import os
import sys
import wave
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, HTTPRedirectHandler, build_opener

API = "https://api.surus.dev/functions/v1"
MODELO = "surus-lat/Llama-3.2-3B-Orpheus-Rioplatense-1795"
VOZ = "female"
TEXTO = ("¿Cómo evitás que este péndulo se caiga? "
         "Mirá cómo el ángulo converge hacia cero. "
         "Eso es realimentación: medir, calcular y actuar.")
MAX_BYTES = 8 * 1024 * 1024
SALIDA = Path(__file__).resolve().parents[2] / "build/voz/muestra_surus.wav"


class SinRedireccion(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def solicitud(ruta, datos=None):
    clave = os.environ.get("SURUS_API_KEY", "").strip()
    if not clave:
        raise RuntimeError("Falta SURUS_API_KEY; no se realizó ninguna solicitud.")
    encabezados = {"Authorization": "Bearer " + clave}
    cuerpo = None
    if datos is not None:
        encabezados["Content-Type"] = "application/json"
        cuerpo = json.dumps(datos, ensure_ascii=False).encode("utf-8")
    req = Request(API + ruta, data=cuerpo, headers=encabezados)
    try:
        with build_opener(SinRedireccion()).open(req, timeout=60) as respuesta:
            contenido = respuesta.read(MAX_BYTES + 1)
    except HTTPError as exc:
        raise RuntimeError(f"HTTP {exc.code}; no se reintentó la solicitud.") from None
    except (URLError, TimeoutError) as exc:
        raise RuntimeError("No se obtuvo respuesta del proveedor; no se reintentó.") from None
    if len(contenido) > MAX_BYTES:
        raise RuntimeError("Respuesta demasiado grande.")
    return contenido


def catalogo():
    datos = json.loads(solicitud("/models"))
    modelos = datos.get("data", [])
    return [m for m in modelos if (m.get("name") or m.get("id")) == MODELO]


def decodificar_wav(contenido):
    # La documentación muestra tanto WAV directo como JSON con audio base64.
    if not contenido.startswith(b"RIFF"):
        try:
            datos = json.loads(contenido)
            audio = datos["audio"]
            prefijo = "data:audio/wav;base64,"
            if audio.startswith(prefijo):
                audio = audio[len(prefijo):]
            contenido = base64.b64decode(audio, validate=True)
        except (ValueError, TypeError, KeyError, AttributeError, binascii.Error) as exc:
            raise ValueError("Respuesta sin audio WAV válido.") from exc
    try:
        with wave.open(io.BytesIO(contenido), "rb") as wav:
            frecuencia = wav.getframerate()
            cuadros = wav.getnframes()
            muestras = wav.readframes(cuadros)
            esperado = cuadros * wav.getnchannels() * wav.getsampwidth()
            if not frecuencia or not cuadros or len(muestras) != esperado:
                raise ValueError("WAV vacío o incompleto.")
            duracion = cuadros / frecuencia
            if duracion <= 0 or duracion > 60:
                raise ValueError("Duración fuera de los límites de la muestra.")
    except (wave.Error, EOFError) as exc:
        raise ValueError("Respuesta no reconocida como WAV PCM.") from exc
    return contenido, duracion


def muestra(credito_verificado=False, destino=SALIDA):
    # Este bloqueo no sustituye el límite de gasto configurado en el proveedor.
    if not credito_verificado:
        raise RuntimeError("Primero verificá los créditos gratuitos y el bloqueo de cargos.")
    destino = Path(destino)
    if destino.exists():
        _, duracion = decodificar_wav(destino.read_bytes())
        return destino, duracion, False
    if not catalogo():
        raise RuntimeError("El modelo rioplatense no aparece en el catálogo.")
    contenido = solicitud("/audio/speech", {
        "model": MODELO,
        "input": TEXTO,
        "voice": VOZ,
        "response_format": "wav",
    })
    audio, duracion = decodificar_wav(contenido)
    destino.parent.mkdir(parents=True, exist_ok=True)
    with destino.open("xb") as archivo:
        archivo.write(audio)
    return destino, duracion, True


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("accion", choices=["catalogo", "muestra"])
    parser.add_argument("--credito-gratuito-verificado", action="store_true")
    args = parser.parse_args()
    try:
        if args.accion == "catalogo":
            resultados = catalogo()
            if not resultados:
                raise RuntimeError("El modelo rioplatense no figura en el catálogo.")
            print(json.dumps(resultados, ensure_ascii=False, indent=2))
        else:
            ruta, duracion, nueva = muestra(args.credito_gratuito_verificado)
            print(f"{'Generada' if nueva else 'Reutilizada'}: {ruta} ({duracion:.2f} s)")
            print("Muestra no aprobada para publicación: falta evaluación sonora y licencia.")
    except (RuntimeError, ValueError, OSError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
