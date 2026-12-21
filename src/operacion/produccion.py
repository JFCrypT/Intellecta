"""Cola durable de producción, prioridad manual y reserva no expropiativa."""
import json
import math
import re
import uuid

from .cola import Cola, json_str

LIMITE_PROMPT = 8000
ESQUEMA = """
CREATE TABLE IF NOT EXISTS solicitudes_produccion (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    clave TEXT NOT NULL UNIQUE,
    origen TEXT NOT NULL CHECK(origen IN ('manual','automatico')),
    prompt TEXT NOT NULL,
    estado TEXT NOT NULL CHECK(estado IN (
        'pendiente','en_curso','producido','fallido','cancelado')),
    creada REAL NOT NULL,
    disponible REAL NOT NULL,
    intentos INTEGER NOT NULL DEFAULT 0,
    max_intentos INTEGER NOT NULL CHECK(max_intentos BETWEEN 1 AND 5),
    token TEXT,
    vence REAL,
    resultado TEXT,
    error TEXT
);
CREATE INDEX IF NOT EXISTS idx_produccion_pendientes
ON solicitudes_produccion(estado, origen, id);
CREATE UNIQUE INDEX IF NOT EXISTS idx_produccion_activa
ON solicitudes_produccion(estado) WHERE estado='en_curso';
"""


class ColaProduccion:
    def __init__(self, cola: Cola):
        self.cola = cola
        with cola.conectar() as con:
            con.executescript(ESQUEMA)

    def _ref(self, id):
        return f"PROD-{id:06d}"

    def _publico(self, fila):
        d = dict(fila)
        d.pop("token", None)
        d.pop("clave", None)
        d["referencia"] = self._ref(d["id"])
        if d["resultado"] is not None:
            d["resultado"] = json.loads(d["resultado"])
        return d

    def encolar(self, prompt, *, origen, clave, max_intentos=3):
        if not isinstance(prompt,str) or not prompt.strip():
            raise ValueError("Ingresá un prompt.")
        texto = prompt.strip()
        if len(texto) > LIMITE_PROMPT or "\x00" in texto:
            raise ValueError(f"El prompt debe contener hasta {LIMITE_PROMPT} caracteres válidos.")
        if origen not in ("manual","automatico"):
            raise ValueError("Origen inválido.")
        if not isinstance(clave,str) or not re.fullmatch("[a-f0-9]{32}",clave):
            raise ValueError("Clave de solicitud inválida.")
        if type(max_intentos) is not int or not 1 <= max_intentos <= 5:
            raise ValueError("Límite de intentos inválido.")
        ahora = self.cola.reloj()
        with self.cola.conectar(True) as con:
            previa = con.execute("SELECT * FROM solicitudes_produccion WHERE clave=?",
                                (clave,)).fetchone()
            if previa:
                if previa["prompt"] != texto or previa["origen"] != origen or previa["max_intentos"] != max_intentos:
                    raise ValueError("La clave ya corresponde a otra solicitud.")
                return self._publico(previa)
            cur = con.execute("""INSERT INTO solicitudes_produccion
                              (clave,origen,prompt,estado,creada,disponible,max_intentos)
                              VALUES (?,?,?,'pendiente',?,?,?)""",
                              (clave,origen,texto,ahora,ahora,max_intentos))
            id = cur.lastrowid
            self.cola.evento(con,"produccion_encolada",self._ref(id),{"origen":origen})
            return self._publico(con.execute("SELECT * FROM solicitudes_produccion WHERE id=?",(id,)).fetchone())

    def cancelar(self, id):
        with self.cola.conectar(True) as con:
            t = con.execute("SELECT * FROM solicitudes_produccion WHERE id=?",(id,)).fetchone()
            if not t:
                raise KeyError("Solicitud no encontrada.")
            if t["estado"]=="cancelado":
                return self._publico(t)
            if t["estado"]!="pendiente":
                raise ValueError("Solo se cancela una solicitud pendiente; no se interrumpe la producción activa.")
            con.execute("UPDATE solicitudes_produccion SET estado='cancelado' WHERE id=?",(id,))
            self.cola.evento(con,"produccion_cancelada",self._ref(id),{})
            return self._publico(con.execute("SELECT * FROM solicitudes_produccion WHERE id=?",(id,)).fetchone())

    def reclamar(self, lease=900):
        """Un solo worker lógico activo; las solicitudes manuales conservan FIFO."""
        if not isinstance(lease,(int,float)) or not math.isfinite(lease) or lease<=0:
            raise ValueError("Reserva inválida.")
        ahora=self.cola.reloj()
        with self.cola.conectar(True) as con:
            for t in con.execute("""SELECT * FROM solicitudes_produccion
                                  WHERE estado='en_curso' AND vence<=?""",(ahora,)).fetchall():
                estado="fallido" if t["intentos"]>=t["max_intentos"] else "pendiente"
                con.execute("""UPDATE solicitudes_produccion SET estado=?,token=NULL,vence=NULL,
                               error='reserva vencida',disponible=? WHERE id=?""",(estado,ahora,t["id"]))
                self.cola.evento(con,"produccion_reserva_vencida",self._ref(t["id"]),{"estado":estado})
            if con.execute("SELECT valor FROM ajustes WHERE clave='pausa'").fetchone()[0]=="1":
                return None
            if con.execute("SELECT 1 FROM solicitudes_produccion WHERE estado='en_curso'").fetchone():
                return None
            # Elegir la primera solicitud por prioridad y orden de ingreso. Durante
            # el backoff de un pedido manual, no adelantar un automático.
            t=con.execute("""SELECT * FROM solicitudes_produccion WHERE estado='pendiente'
                            AND intentos<max_intentos
                            ORDER BY CASE origen WHEN 'manual' THEN 0 ELSE 1 END, id LIMIT 1""").fetchone()
            if not t or t["disponible"]>ahora:
                return None
            token=uuid.uuid4().hex
            con.execute("""UPDATE solicitudes_produccion SET estado='en_curso',token=?,vence=?,
                           intentos=intentos+1 WHERE id=?""",(token,ahora+lease,t["id"]))
            self.cola.evento(con,"produccion_reservada",self._ref(t["id"]),{"origen":t["origen"],"intento":t["intentos"]+1})
            return dict(con.execute("SELECT * FROM solicitudes_produccion WHERE id=?",(t["id"],)).fetchone())

    def _vigente(self, con, trabajo):
        t=con.execute("SELECT * FROM solicitudes_produccion WHERE id=?",(trabajo["id"],)).fetchone()
        if not t or t["estado"]!="en_curso" or t["token"]!=trabajo["token"] or t["vence"]<=self.cola.reloj():
            raise ValueError("Reserva de producción inválida o vencida.")
        return t

    def renovar(self, trabajo, lease=900):
        if not isinstance(lease,(int,float)) or not math.isfinite(lease) or lease<=0:
            raise ValueError("Reserva inválida.")
        with self.cola.conectar(True) as con:
            t=self._vigente(con,trabajo)
            con.execute("UPDATE solicitudes_produccion SET vence=? WHERE id=?",(self.cola.reloj()+lease,t["id"]))

    def completar(self, trabajo, *, sha256, artefacto):
        """Registra la salida de un worker autorizado; no autoriza publicación."""
        if not isinstance(sha256,str) or not re.fullmatch("[a-f0-9]{64}",sha256):
            raise ValueError("SHA-256 de salida inválido.")
        if not isinstance(artefacto,str) or not artefacto.strip() or len(artefacto)>500:
            raise ValueError("Referencia de artefacto inválida.")
        resultado={"sha256":sha256,"artefacto":artefacto,"estado_calidad":"cuarentena",
                   "publicacion_permitida":False}
        with self.cola.conectar(True) as con:
            t=self._vigente(con,trabajo)
            con.execute("""UPDATE solicitudes_produccion SET estado='producido',token=NULL,
                           vence=NULL,error=NULL,resultado=? WHERE id=?""",(json_str(resultado),t["id"]))
            self.cola.evento(con,"produccion_completada",self._ref(t["id"]),{"estado_calidad":"cuarentena"})

    def fallar(self, trabajo, motivo, *, recuperable=True):
        with self.cola.conectar(True) as con:
            t=self._vigente(con,trabajo)
            estado="pendiente" if recuperable and t["intentos"]<t["max_intentos"] else "fallido"
            # Los detalles técnicos completos corresponden al log privado del worker.
            error=str(motivo)[:300]
            con.execute("""UPDATE solicitudes_produccion SET estado=?,token=NULL,vence=NULL,
                           error=?,disponible=? WHERE id=?""",
                        (estado,error,self.cola.reloj()+2**t["intentos"],t["id"]))
            self.cola.evento(con,"produccion_error",self._ref(t["id"]),{"estado":estado})

    def resumen(self):
        with self.cola.conectar() as con:
            con.execute("BEGIN")
            pendientes=[self._publico(x) for x in con.execute("""SELECT * FROM solicitudes_produccion
                      WHERE estado='pendiente'
                      ORDER BY CASE origen WHEN 'manual' THEN 0 ELSE 1 END,id""")]
            activa=con.execute("SELECT * FROM solicitudes_produccion WHERE estado='en_curso'").fetchone()
            historial=[self._publico(x) for x in con.execute("""SELECT * FROM solicitudes_produccion
                         WHERE estado IN ('producido','fallido','cancelado') ORDER BY id DESC LIMIT 30""")]
            return {"activa":self._publico(activa) if activa else None,
                    "pendientes":pendientes,"historial":historial,
                    "pausa":con.execute("SELECT valor FROM ajustes WHERE clave='pausa'").fetchone()[0]=="1",
                    # El pipeline temático general todavía no está conectado.
                    "worker_habilitado":False,"publicacion_real_habilitada":False}
