"""Cola SQLite transaccional. Exclusivamente simulación de publicación."""
from contextlib import contextmanager
from pathlib import Path
import hashlib
import json
import sqlite3
import time
import uuid

PLATAFORMAS = ("instagram", "tiktok")
FILTROS = ("cientifico", "originalidad", "licencias", "acento_argentino",
           "sincronizacion", "formato", "umbral_visual", "cumplimiento")
ESTADOS = ("candidato", "investigado", "validado", "guionado", "renderizado",
           "calidad_aprobada", "programado", "publicado", "medido", "rechazado",
           "cuarentena")
ESQUEMA = """
CREATE TABLE IF NOT EXISTS ajustes (clave TEXT PRIMARY KEY, valor TEXT NOT NULL);
INSERT OR IGNORE INTO ajustes VALUES ('pausa', '0');
CREATE TABLE IF NOT EXISTS episodios (
    id TEXT PRIMARY KEY, titulo TEXT NOT NULL, version TEXT NOT NULL,
    sha256 TEXT NOT NULL, estado TEXT NOT NULL, filtros TEXT NOT NULL,
    es_simulacion INTEGER NOT NULL CHECK(es_simulacion IN (0,1)),
    evidencia TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS trabajos (
    id TEXT PRIMARY KEY, episodio TEXT NOT NULL REFERENCES episodios(id),
    plataforma TEXT NOT NULL, estado TEXT NOT NULL,
    intentos INTEGER NOT NULL DEFAULT 0, max_intentos INTEGER NOT NULL,
    disponible REAL NOT NULL, vence REAL, token TEXT, error TEXT,
    resultado TEXT, UNIQUE (episodio, plataforma)
);
CREATE TABLE IF NOT EXISTS recibos (
    trabajo TEXT PRIMARY KEY REFERENCES trabajos(id), resultado TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS eventos (
    id INTEGER PRIMARY KEY, fecha REAL NOT NULL, tipo TEXT NOT NULL,
    referencia TEXT NOT NULL, detalle TEXT NOT NULL
);
"""

def json_str(obj):
    return json.dumps(obj, ensure_ascii=False, sort_keys=True)


def hash_archivo(ruta):
    with Path(ruta).open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


class Cola:
    def __init__(self, ruta, reloj=time.time):
        self.ruta = Path(ruta)
        self.ruta.parent.mkdir(parents=True, exist_ok=True)
        self.reloj = reloj
        with self.conectar() as con:
            con.executescript(ESQUEMA)

    @contextmanager
    def conectar(self, escritura=False):
        con = sqlite3.connect(self.ruta, timeout=10, isolation_level=None)
        con.row_factory = sqlite3.Row
        con.execute("PRAGMA foreign_keys=ON")
        con.execute("PRAGMA busy_timeout=10000")
        try:
            if escritura:
                con.execute("BEGIN IMMEDIATE")
            yield con
            if escritura:
                con.commit()
        except BaseException:
            con.rollback()
            raise
        finally:
            con.close()

    def evento(self, con, tipo, ref, detalle):
        con.execute("INSERT INTO eventos(fecha,tipo,referencia,detalle) VALUES (?,?,?,?)",
                    (self.reloj(), tipo, ref, json_str(detalle)))

    def registrar(self, episodio, titulo, version, sha256, filtros, evidencia,
                  *, simulacion=False):
        if (not episodio or not titulo or not version or len(sha256) != 64
                or any(c not in "0123456789abcdef" for c in sha256)):
            raise ValueError("Identificación o hash inválidos")
        if set(filtros) != set(FILTROS) or any(
                v is not None and type(v) is not bool for v in filtros.values()):
            raise ValueError("Los filtros críticos deben estar completos")
        aprobado = all(v is True for v in filtros.values())
        estado = "calidad_aprobada" if aprobado else "cuarentena"
        valores = (episodio, titulo, version, sha256, estado, json_str(filtros),
                   int(simulacion), json_str(evidencia))
        with self.conectar(True) as con:
            actual = con.execute("SELECT * FROM episodios WHERE id=?", (episodio,)).fetchone()
            if actual:
                # Un registro versionado es inmutable; se puede reimportar.
                if any(actual[k] != v for k, v in zip(
                        ("id","titulo","version","sha256","estado","filtros",
                         "es_simulacion","evidencia"), valores) if k != "estado"):
                    raise ValueError("El identificador ya existe con otra evidencia")
                return actual["estado"]
            con.execute("INSERT INTO episodios VALUES (?,?,?,?,?,?,?,?)", valores)
            self.evento(con, "episodio_registrado", episodio, {"estado": estado})
        return estado

    def programar_simulacion(self, episodio, plataforma, fecha=None, max_intentos=3):
        if plataforma not in PLATAFORMAS or not 1 <= max_intentos <= 5:
            raise ValueError("Plataforma o límite de intentos inválido")
        with self.conectar(True) as con:
            ep = con.execute("SELECT * FROM episodios WHERE id=?", (episodio,)).fetchone()
            if not ep or not ep["es_simulacion"] or ep["estado"] not in (
                    "calidad_aprobada", "programado", "publicado"):
                raise ValueError("Solo se programan casos de prueba aprobados")
            if not all(v is True for v in json.loads(ep["filtros"]).values()):
                raise ValueError("Filtros críticos pendientes")
            clave = hashlib.sha256(f"{episodio}:{plataforma}:{ep['sha256']}".encode()).hexdigest()
            existe = con.execute("SELECT id FROM trabajos WHERE id=?", (clave,)).fetchone()
            if not existe:
                con.execute("""INSERT INTO trabajos(id,episodio,plataforma,estado,max_intentos,disponible)
                               VALUES (?,?,?,'pendiente',?,?)""",
                            (clave, episodio, plataforma, max_intentos,
                             fecha if fecha is not None else self.reloj()))
                con.execute("UPDATE episodios SET estado='programado' WHERE id=?", (episodio,))
                self.evento(con, "programado_simulado", clave, {"plataforma": plataforma})
            return clave

    def pausa(self, valor):
        with self.conectar(True) as con:
            con.execute("UPDATE ajustes SET valor=? WHERE clave='pausa'", (str(int(valor)),))
            self.evento(con, "pausa_global", "sistema", {"pausa": bool(valor)})

    def reclamar(self, lease=60):
        ahora = self.reloj()
        if lease <= 0:
            raise ValueError("Duración de reserva inválida")
        with self.conectar(True) as con:
            # Un recibo persistido significa que la acción simulada ya ocurrió.
            for t in con.execute("SELECT * FROM trabajos WHERE estado='en_curso' AND vence<=?",
                                 (ahora,)).fetchall():
                r = con.execute("SELECT resultado FROM recibos WHERE trabajo=?", (t["id"],)).fetchone()
                if r:
                    self._cerrar(con, t, r["resultado"])
                else:
                    estado = "fallido" if t["intentos"] >= t["max_intentos"] else "pendiente"
                    con.execute("""UPDATE trabajos SET estado=?,token=NULL,vence=NULL,
                                   error='reserva vencida',disponible=? WHERE id=?""",
                                (estado, ahora, t["id"]))
                    self.evento(con, "reserva_vencida", t["id"], {"estado": estado})
            if con.execute("SELECT valor FROM ajustes WHERE clave='pausa'").fetchone()[0] == "1":
                return None
            t = con.execute("""SELECT t.* FROM trabajos t JOIN episodios e ON e.id=t.episodio
                               WHERE t.estado='pendiente' AND t.disponible<=?
                               AND t.intentos<t.max_intentos AND e.es_simulacion=1
                               AND e.estado='programado' ORDER BY t.disponible,t.id LIMIT 1""",
                            (ahora,)).fetchone()
            if not t:
                return None
            token = uuid.uuid4().hex
            con.execute("""UPDATE trabajos SET estado='en_curso',intentos=intentos+1,
                           vence=?,token=? WHERE id=?""", (ahora+lease, token, t["id"]))
            self.evento(con, "reserva", t["id"], {"intento": t["intentos"]+1})
            return dict(con.execute("SELECT * FROM trabajos WHERE id=?", (t["id"],)).fetchone())

    def _vigente(self, con, trabajo):
        t = con.execute("SELECT * FROM trabajos WHERE id=?", (trabajo["id"],)).fetchone()
        if (not t or t["estado"] != "en_curso" or t["token"] != trabajo["token"]
                or t["vence"] <= self.reloj()):
            raise ValueError("Reserva inválida o vencida")
        return t

    def publicar_simulado(self, trabajo):
        """No hay llamadas a redes sociales. El recibo es idempotente y durable."""
        with self.conectar(True) as con:
            t = self._vigente(con, trabajo)
            if con.execute("SELECT valor FROM ajustes WHERE clave='pausa'").fetchone()[0] == "1":
                raise ValueError("Sistema pausado")
            ep = con.execute("SELECT * FROM episodios WHERE id=?", (t["episodio"],)).fetchone()
            if not ep["es_simulacion"] or not all(v is True for v in json.loads(ep["filtros"]).values()):
                raise ValueError("Caso no autorizado")
            resultado = f"SIMULADO-{t['plataforma']}-{t['id'][:16]}"
            con.execute("INSERT OR IGNORE INTO recibos VALUES (?,?)", (t["id"], resultado))
            return con.execute("SELECT resultado FROM recibos WHERE trabajo=?",
                               (t["id"],)).fetchone()[0]

    def _cerrar(self, con, t, resultado):
        con.execute("""UPDATE trabajos SET estado='completado',resultado=?,token=NULL,
                       vence=NULL,error=NULL WHERE id=?""", (resultado, t["id"]))
        self.evento(con, "completado_simulado", t["id"], {"resultado": resultado})
        # Publicado se refiere únicamente al escenario ficticio.
        total = con.execute("""SELECT count(*) FROM trabajos WHERE episodio=?
                               AND estado='completado'""", (t["episodio"],)).fetchone()[0]
        if total == len(PLATAFORMAS):
            con.execute("UPDATE episodios SET estado='publicado' WHERE id=?", (t["episodio"],))

    def completar(self, trabajo):
        with self.conectar(True) as con:
            t = self._vigente(con, trabajo)
            r = con.execute("SELECT resultado FROM recibos WHERE trabajo=?", (t["id"],)).fetchone()
            if not r:
                raise ValueError("Sin recibo de acción simulada")
            self._cerrar(con, t, r["resultado"])

    def fallar(self, trabajo, error, recuperable=True):
        with self.conectar(True) as con:
            t = self._vigente(con, trabajo)
            r = con.execute("SELECT resultado FROM recibos WHERE trabajo=?", (t["id"],)).fetchone()
            if r:
                self._cerrar(con,t,r["resultado"])
                return
            estado = "pendiente" if recuperable and t["intentos"] < t["max_intentos"] else "fallido"
            con.execute("""UPDATE trabajos SET estado=?,error=?,token=NULL,vence=NULL,
                           disponible=? WHERE id=?""",
                        (estado, str(error)[:300], self.reloj()+2**t["intentos"], t["id"]))
            self.evento(con, "error_simulado", t["id"], {"estado": estado, "error": str(error)[:300]})

    def resumen(self):
        with self.conectar() as con:
            con.execute("BEGIN")
            episodios = [dict(r) for r in con.execute("SELECT * FROM episodios ORDER BY id")]
            for ep in episodios:
                ep["filtros"] = json.loads(ep["filtros"])
                ep["evidencia"] = json.loads(ep["evidencia"])
                ep["es_simulacion"] = bool(ep["es_simulacion"])
            trabajos = [dict(r) for r in con.execute(
                """SELECT id,episodio,plataforma,estado,intentos,max_intentos,disponible,error,resultado
                   FROM trabajos ORDER BY episodio,plataforma""")]
            return {"modo": "simulacion", "publicacion_real_habilitada": False,
                    "pausa": con.execute("SELECT valor FROM ajustes WHERE clave='pausa'").fetchone()[0]=="1",
                    "episodios": episodios, "trabajos": trabajos,
                    "recibos_simulados": con.execute("SELECT count(*) FROM recibos").fetchone()[0],
                    "eventos": [dict(r) for r in con.execute(
                        "SELECT * FROM eventos ORDER BY id DESC LIMIT 100")]}
