"""Empaqueta únicamente las láminas registradas, sin modificar candidatas."""
import argparse
import json
import shutil
import tempfile
import zipfile
from pathlib import Path

from pypdf import PdfReader
from reportlab.lib.utils import ImageReader
from reportlab.pdfgen.canvas import Canvas

from validar_reserva import ROOT, archivo, exigir, sha256, validar_reserva

# Lista explícita de fuentes y verificadores; ningún archivo ajeno o medio
# no registrado se incorpora por coincidencia de un glob.
SOPORTE_RAIZ = ("style.py", "control_style.py", "QA_control.py",
                "validar_reserva.py", "preparar_revision.py",
                "test_reserva.py", "AUDITORIA_CATEDRA.md", "AUDITORIA_FINAL.md",
                "qa_transistores_independiente.py")
SOPORTE_PIEZA = ("MANIFEST.json", "QA.json", "QA_NUMERICO.json", "SHA256SUMS.txt",
                 "generar.py", "generar_cs002.py", "generar_cs009.py",
                 "verificar.py", "verificar_cs002.py", "verificar_cs009.py",
                 "test_cs006.py", "test_cs007.py", "test_cs008.py", "render.py", "verify.py")
TITULOS = dict(zip((f"CS{i:03}" for i in range(1, 17)), (
    "Filtros activos", "Amplificadores operacionales", "Tabla de Laplace",
    "Álgebra de bloques", "Sistemas de primer y segundo orden", "PID y Ziegler–Nichols",
    "PLC: Ladder y ST", "Compuertas lógicas", "Circuitos RC, RL y RLC", "PWM",
    "UART, SPI, I²C y CAN", "Criptografía", "TCP/IP", "Activaciones en redes neuronales",
    "Pequeña señal BJT", "Pequeña señal MOSFET/FET")))


def copiar(root, snapshot, ruta):
    origen = archivo(root / ruta)
    destino = snapshot / ruta
    destino.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(origen, destino)
    return ruta.as_posix()


def preparar(root, salida, piezas_por_pdf=8):
    root, salida = Path(root).resolve(), Path(salida).resolve()
    exigir(piezas_por_pdf > 0, "Cantidad de piezas por PDF inválida")
    exigir(not salida.exists(), f"La salida ya existe; no se sobrescribe: {salida}")
    piezas = validar_reserva(root)
    salida.parent.mkdir(parents=True, exist_ok=True)
    # Trabajar con una instantánea validada, evitando cambios sobre originales.
    with tempfile.TemporaryDirectory(dir=salida.parent, prefix=".revision-") as tmp:
        tmp = Path(tmp)
        snapshot, entregas = tmp / "snapshot", tmp / "entregas"
        snapshot.mkdir()
        entregas.mkdir()
        rutas = [copiar(root, snapshot, Path("INDICE_REVISION.json"))]
        for nombre in SOPORTE_RAIZ:
            if (root / nombre).exists():
                rutas.append(copiar(root, snapshot, Path(nombre)))
        for pieza in piezas:
            cs = pieza["id"]
            for nombre in ("MANIFEST_REVISION.json", "QA.md"):
                rutas.append(copiar(root, snapshot, Path(cs) / nombre))
            for nombre in SOPORTE_PIEZA:
                if (root / cs / nombre).exists():
                    rutas.append(copiar(root, snapshot, Path(cs) / nombre))
            for foto in pieza["archivos"]:
                rutas.append(copiar(root, snapshot, Path(cs) / foto["nombre"]))
        exigir(validar_reserva(snapshot) == piezas, "La instantánea cambió")
        indice_pdf, pdfs = [], []
        for n in range(0, len(piezas), piezas_por_pdf):
            lote = piezas[n:n + piezas_por_pdf]
            tramo = lote[0]["id"] + "-" + lote[-1]["id"]
            nombre = f"Intellecta_{tramo}_revision.pdf"
            pdf = entregas / nombre
            c = Canvas(str(pdf), pagesize=(1080, 1350), pageCompression=1)
            c.setTitle(f"Intellecta — {tramo}: revisión visual")
            c.setAuthor("Intellecta")
            pagina = 1
            for pieza in lote:
                cs = pieza["id"]
                titulo = TITULOS.get(cs, cs)
                c.bookmarkPage(cs)
                c.addOutlineEntry(f"{cs} — {titulo} ({pieza['version']})", cs, 0, False)
                indice_pdf.append({"id": cs, "version": pieza["version"], "pdf": nombre,
                                   "pagina_inicio": pagina, "paginas": len(pieza["archivos"])})
                for foto in pieza["archivos"]:
                    c.drawImage(ImageReader(str(snapshot / cs / foto["nombre"])),
                                0, 0, width=1080, height=1350)
                    c.showPage()
                    pagina += 1
            c.save()
            exigir(len(PdfReader(str(pdf)).pages) == pagina - 1, "PDF incompleto")
            pdfs.append({"archivo": nombre, "paginas": pagina - 1, "sha256": sha256(pdf)})

        tramo = piezas[0]["id"] + "-" + piezas[-1]["id"]
        zip_path = entregas / f"Intellecta_{tramo}_reserva_revision.zip"
        with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as z:
            for ruta in rutas:
                z.write(snapshot / ruta, ruta)
            z.writestr("INDICE_PDF.json", json.dumps(indice_pdf, ensure_ascii=False, indent=2))
            z.writestr("ESTADO.txt", "Reserva privada. El empaquetado no concede aprobación visual "
                       "ni autorización de publicación. Verificar cada versión y hash.\n")
        with zipfile.ZipFile(zip_path) as z:
            exigir(z.testzip() is None, "ZIP no íntegro")
            exigir(set(z.namelist()) == set(rutas) | {"INDICE_PDF.json", "ESTADO.txt"}
                   and len(z.namelist()) == len(rutas) + 2, "Inventario ZIP inválido")
            for ruta in rutas:
                exigir(z.read(ruta) == (snapshot / ruta).read_bytes(), f"ZIP distinto: {ruta}")
        informe = {"piezas": len(piezas), "laminas": sum(p["paginas"] for p in pdfs),
                   "pdfs": pdfs, "zip": zip_path.name, "zip_sha256": sha256(zip_path)}
        exigir(informe["laminas"] == sum(len(p["archivos"]) for p in piezas), "Conteo desigual")
        entregas.rename(salida)
        return informe


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--salida", type=Path, required=True, help="Directorio nuevo")
    parser.add_argument("--piezas-por-pdf", type=int, default=8)
    args = parser.parse_args()
    try:
        resultado = preparar(args.root, args.salida, args.piezas_por_pdf)
    except (ValueError, OSError) as exc:
        parser.exit(1, f"Empaquetado fallido: {exc}\n")
    print(json.dumps(resultado, ensure_ascii=False))


if __name__ == "__main__":
    main()

