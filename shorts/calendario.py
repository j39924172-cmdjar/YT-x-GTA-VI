"""Calendario de publicación de VICECITY DAYS TV (decisión de Adam, 01/12/2026).

  Lunes 2 Shorts · Martes 2 Shorts · Miércoles 1 vídeo largo · Jueves 2 Shorts · Viernes 2 Shorts · Sábado 2 Shorts · Domingo 1 vídeo largo

Horas (Madrid): Shorts a las 00:30 y a las 18:30 (más de 6 h entre ellos; 18:30-12:30 en EE. UU.); largos a las 18:00.

  python shorts/calendario.py siguiente        # primer hueco libre (fecha, tipo, publishAt en UTC) en las próximas 72 h
  python shorts/calendario.py semana           # huecos de los próximos 7 días y qué hay programado en cada uno
  python shorts/calendario.py oficina /tmp/cal.json   # JSON para "estado"/"calendario" de la oficina

Los huecos ocupados salen de docs/subidas.json: "programado" (programado en YouTube) o "hueco" (largo en borrador que Adam publica a esa hora).
"""
from __future__ import annotations

import json
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

MAD = ZoneInfo("Europe/Madrid")
RAIZ = Path(__file__).resolve().parent.parent
REGISTRO = RAIZ / "docs" / "subidas.json"
# lunes=0 … domingo=6
PLAN = {0: "short", 1: "short", 2: "largo", 3: "short", 4: "short", 5: "short", 6: "largo"}
HORAS = {"short": [(0, 30), (18, 30)], "largo": [(18, 0)]}
DIAS = ["lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo"]


def huecos(desde: datetime, dias: int = 7):
    d0 = desde.astimezone(MAD).date()
    for k in range(dias + 1):
        dia = d0 + timedelta(days=k)
        tipo = PLAN[dia.weekday()]
        for h, m in HORAS[tipo]:
            t = datetime(dia.year, dia.month, dia.day, h, m, tzinfo=MAD)
            yield t, tipo


def ocupados() -> dict[str, str]:
    reg = json.loads(REGISTRO.read_text()) if REGISTRO.exists() else []
    return {(x.get("programado") or x.get("hueco")): x["ref"] + ("" if x.get("programado") else " (borrador: Adam pone miniatura y publica)") for x in reg if x.get("programado") or x.get("hueco")}


def utc(t: datetime) -> str:
    return t.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def libres(margen_min: int = 75, horizonte_h: int = 72):
    """Huecos libres a los que todavía da tiempo (margen para producir y procesar)."""
    ahora = datetime.now(timezone.utc)
    occ = ocupados()
    for t, tipo in huecos(ahora, 3):
        if t < ahora + timedelta(minutes=margen_min) or t > ahora + timedelta(hours=horizonte_h):
            continue
        if utc(t) not in occ:
            yield t, tipo


def siguiente() -> None:
    for t, tipo in libres():
        print(json.dumps({"tipo": tipo, "publishAt": utc(t), "madrid": f"{DIAS[t.weekday()]} {t:%d/%m %H:%M}"}, ensure_ascii=False))
        return
    print(json.dumps({"tipo": None, "nota": "No hay huecos libres en las próximas 72 h"}, ensure_ascii=False))


def semana() -> None:
    occ = ocupados()
    for t, tipo in huecos(datetime.now(timezone.utc), 7):
        print(f"{DIAS[t.weekday()]:9} {t:%d/%m %H:%M}  {tipo:5}  {occ.get(utc(t), '— libre —')}")


def oficina(salida: str = "/tmp/cal.json") -> None:
    reg = json.loads(REGISTRO.read_text()) if REGISTRO.exists() else []
    por_hueco = {(x.get("programado") or x.get("hueco")): x for x in reg if x.get("programado") or x.get("hueco")}
    ahora = datetime.now(timezone.utc)
    semana = []
    for t, tipo in huecos(ahora - timedelta(hours=12), 7):
        if t < ahora - timedelta(hours=12):
            continue
        x = por_hueco.get(utc(t))
        item = {"cuando": f"{DIAS[t.weekday()][:3]} {t:%d/%m %H:%M}", "tipo": tipo, "publishAt": utc(t)}
        if x:
            pasado = t <= ahora
            if x.get("programado"):
                est = "✅ publicado" if pasado else "⏰ subido y programado"
            else:
                est = "📝 en borradores: Adam pone la miniatura y lo publica"
            item.update({"ref": x["ref"], "titulo": x["titulo"], "url": f"https://www.youtube.com/watch?v={x['video_id']}", "estado": est})
        semana.append(item)
    Path(salida).write_text(json.dumps({"ts": int(ahora.timestamp() * 1000), "semana": semana}, ensure_ascii=False))
    print(f"{sum(1 for i in semana if i.get('ref'))}/{len(semana)} huecos cubiertos → {salida}")


if __name__ == "__main__":
    cmd, *args = sys.argv[1:] or ["semana"]
    {"siguiente": siguiente, "semana": semana, "oficina": oficina}[cmd](*args)
