"""Supervisión privada del piloto con autenticación básica y pausa global."""
import hmac
import os
from pathlib import Path
from fastapi import Depends, FastAPI, Header, HTTPException
from pydantic import BaseModel, ConfigDict, Field
from fastapi.security import HTTPBasic, HTTPBasicCredentials
from fastapi.responses import HTMLResponse
from .cola import Cola
from .produccion import ColaProduccion, LIMITE_PROMPT


class SolicitudManual(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)
    prompt: str = Field(min_length=1, max_length=LIMITE_PROMPT)
    clave: str = Field(pattern=r"^[a-f0-9]{32}$")


def crear_app(db, clave):
    if len(clave) < 24:
        raise ValueError("Se requiere una clave aleatoria de al menos 24 caracteres")
    cola = Cola(db)
    produccion = ColaProduccion(cola)
    app = FastAPI(title="Intellecta", docs_url=None, redoc_url=None, openapi_url=None)
    auth = HTTPBasic()

    def acceso(c: HTTPBasicCredentials = Depends(auth)):
        usuario = hmac.compare_digest(c.username.encode(), b"intellecta")
        valida = hmac.compare_digest(c.password.encode(), clave.encode())
        if not (usuario and valida):
            raise HTTPException(401, "Acceso no autorizado", headers={"WWW-Authenticate": "Basic"})

    @app.middleware("http")
    async def proteger(request, call_next):
        respuesta = await call_next(request)
        respuesta.headers["Cache-Control"] = "no-store"
        respuesta.headers["X-Content-Type-Options"] = "nosniff"
        respuesta.headers["X-Frame-Options"] = "DENY"
        respuesta.headers["Content-Security-Policy"] = (
            "default-src 'none'; style-src 'unsafe-inline'; script-src 'unsafe-inline'; "
            "connect-src 'self'; frame-ancestors 'none'; base-uri 'none'")
        return respuesta

    @app.get("/api/resumen", dependencies=[Depends(acceso)])
    def resumen():
        return cola.resumen()

    @app.get("/api/produccion", dependencies=[Depends(acceso)])
    def resumen_produccion():
        return produccion.resumen()

    # Cabecera no simple para impedir POST cross-origin de formularios.
    def confirmacion(x_intellecta: str = Header(default="")):
        if x_intellecta != "supervision":
            raise HTTPException(403, "Confirmación requerida")

    @app.post("/api/produccion/pedidos", status_code=201,
              dependencies=[Depends(acceso), Depends(confirmacion)])
    def solicitar(pedido: SolicitudManual):
        try:
            return produccion.encolar(pedido.prompt, origen="manual", clave=pedido.clave)
        except ValueError as e:
            raise HTTPException(400, str(e)) from e

    @app.post("/api/produccion/{id}/cancelar",
              dependencies=[Depends(acceso), Depends(confirmacion)])
    def cancelar(id: int):
        try:
            return produccion.cancelar(id)
        except KeyError as e:
            raise HTTPException(404, "Solicitud no encontrada") from e
        except ValueError as e:
            raise HTTPException(409, str(e)) from e

    # Cabecera no simple para impedir POST cross-origin de formularios.
    @app.post("/api/pausa/{valor}", dependencies=[Depends(acceso)])
    def cambiar_pausa(valor: bool, x_intellecta: str = Header(default="")):
        if x_intellecta != "supervision":
            raise HTTPException(403, "Confirmación requerida")
        cola.pausa(valor)
        return {"pausa": valor}

    @app.get("/", response_class=HTMLResponse, dependencies=[Depends(acceso)])
    def principal():
        return (Path(__file__).parent / "dashboard.html").read_text(encoding="utf-8")

    return app


def desde_entorno():
    return crear_app(os.environ.get("INTELLECTA_DB", "build/operacion/piloto.sqlite3"),
                     os.environ.get("INTELLECTA_DASHBOARD_CLAVE", ""))
