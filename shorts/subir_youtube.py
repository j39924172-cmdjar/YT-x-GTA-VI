"""Sube vídeos al canal de Adam con la API oficial de YouTube (permiso OAuth de Google, nunca su contraseña).

  python shorts/subir_youtube.py canal                 # comprueba el permiso y muestra los datos del canal
  python shorts/subir_youtube.py short 27              # sube el Short 27 con los textos de /tmp/publicar.json
  python shorts/subir_youtube.py largo 02              # sube el vídeo largo 02 con su publicacion.md
  python shorts/subir_youtube.py estado <video_id>     # privacidad y estado de procesado de un vídeo
  python shorts/subir_youtube.py short 27 2026-12-02T17:30:00Z   # sube y programa (publishAt en UTC)
  python shorts/subir_youtube.py programar <video_id> <publishAt UTC>
  python shorts/subir_youtube.py permiso               # renovar el permiso: pide código para google.com/device y espera (30 min)

Credenciales: viven SOLO en el contenedor, en /root/.vcdt (client_id, secreto, token.json; permisos 600).
No se suben al repositorio. Si el contenedor se reinicia o pasan 7 días (app en modo prueba), hay que repetir
el permiso con google.com/device (ver docs/subir-youtube.md).

Mientras Google no audite la app, YouTube deja los vídeos subidos por la API en PRIVADO:
Adam solo tiene que cambiarlos a Público o Programar en YouTube Studio.
Registro de subidas: docs/subidas.json.
"""
from __future__ import annotations

import json
import re
import sys
import time
from pathlib import Path

import requests

RAIZ = Path(__file__).resolve().parent.parent
CRED = Path("/root/.vcdt")
TOKEN_URL = "https://www.googleapis.com/oauth2/v4/token"   # oauth2.googleapis.com lleva otra credencial del proxy
API = "https://www.googleapis.com/youtube/v3"
SUBIDA = "https://www.googleapis.com/upload/youtube/v3/videos"
REGISTRO = RAIZ / "docs" / "subidas.json"


def acceso() -> str:
    t = json.loads((CRED / "token.json").read_text())
    r = requests.post(TOKEN_URL, data={"client_id": (CRED / "client_id").read_text().strip(),
                                       "client_secret": (CRED / "secreto").read_text().strip(),
                                       "refresh_token": t["refresh_token"], "grant_type": "refresh_token"}, timeout=30)
    j = r.json()
    if "access_token" not in j:
        raise SystemExit(f"Sin permiso: {j.get('error')} {j.get('error_description', '')} → repetir google.com/device")
    return j["access_token"]


def cab(tok: str) -> dict:
    return {"Authorization": f"Bearer {tok}"}


def canal() -> None:
    j = requests.get(f"{API}/channels", params={"part": "snippet,statistics", "mine": "true"}, headers=cab(acceso()), timeout=30).json()
    for i in j.get("items", []):
        s = i["statistics"]
        print(i["snippet"]["title"], "· suscriptores", s.get("subscriberCount"), "· visualizaciones", s.get("viewCount"), "· vídeos", s.get("videoCount"))


def subir(archivo: Path, titulo: str, descripcion: str, etiquetas: list[str], ref: str, cuando: str | None = None) -> str:
    tok = acceso()
    cuerpo = {
        "snippet": {"title": titulo[:100], "description": descripcion[:5000], "tags": etiquetas[:30], "categoryId": "20",
                    "defaultLanguage": "en", "defaultAudioLanguage": "en"},
        "status": {"privacyStatus": "private", "selfDeclaredMadeForKids": False, "containsSyntheticMedia": False,
                   "embeddable": True, "publicStatsViewable": True, "license": "youtube"},
    }
    if cuando:
        cuerpo["status"]["publishAt"] = cuando
    tam = archivo.stat().st_size
    ini = requests.post(SUBIDA, params={"uploadType": "resumable", "part": "snippet,status"}, json=cuerpo,
                        headers={**cab(tok), "X-Upload-Content-Type": "video/mp4", "X-Upload-Content-Length": str(tam)}, timeout=60)
    if ini.status_code != 200:
        raise SystemExit(f"Error al empezar la subida: {ini.status_code} {ini.text[:400]}")
    url = ini.headers["Location"]
    trozo, pos = 16 * 1024 * 1024, 0
    with archivo.open("rb") as f:
        while True:
            f.seek(pos)
            datos = f.read(trozo)
            fin = pos + len(datos) - 1
            r = requests.put(url, data=datos, headers={"Content-Length": str(len(datos)), "Content-Range": f"bytes {pos}-{fin}/{tam}"}, timeout=600)
            if r.status_code in (200, 201):
                vid = r.json()["id"]
                break
            if r.status_code == 308:
                rango = r.headers.get("Range")
                pos = int(rango.split("-")[1]) + 1 if rango else 0
                print(f"  subido {pos * 100 // tam} %")
                continue
            raise SystemExit(f"Error en la subida: {r.status_code} {r.text[:400]}")
    reg = json.loads(REGISTRO.read_text()) if REGISTRO.exists() else []
    reg.append({"ref": ref, "video_id": vid, "titulo": titulo, "url": f"https://youtu.be/{vid}", "subido": time.strftime("%Y-%m-%d %H:%M UTC", time.gmtime()), "privacidad": "private", **({"programado": cuando} if cuando else {})})
    REGISTRO.write_text(json.dumps(reg, indent=1, ensure_ascii=False))
    print(f"✓ {ref} subido: https://youtu.be/{vid} (privado{', programado ' + cuando if cuando else ''})")
    return vid


def etiquetas_de(texto: str) -> list[str]:
    return [t.strip("#") for t in re.findall(r"#\w+", texto)]


def short(n: str, cuando: str | None = None) -> None:
    d = json.loads(Path("/tmp/publicar.json").read_text())
    s = next(x for x in d["shorts"] if x["n"] == n.zfill(2))
    arch = RAIZ / "shorts" / s["carpeta"] / s["archivo"]
    subir(arch, s["titulo"], s["descripcion"], ["GTA 6", "GTA VI", "Shorts"] + etiquetas_de(s["descripcion"]), f"short {s['n']}", cuando)


def largo(n: str, cuando: str | None = None) -> None:
    carp = next((RAIZ / "largos").glob(f"{n.zfill(2)}-*"))
    pub = (carp / "publicacion.md").read_text()
    titulo = re.search(r"^1\. \*\*(.+?)\*\*", pub, re.M).group(1)
    desc = re.search(r"## Descripción.*?```\n(.*?)```", pub, re.S).group(1).strip()
    tags = [t.strip() for t in re.search(r"## Etiquetas\n(.+)", pub).group(1).split(",")]
    arch = next(p for p in carp.glob("VCDT_*.mp4") if "ligero" not in p.name)
    vid = subir(arch, titulo, desc, tags, f"largo {n}", cuando)
    srt = carp / "subtitulos.srt"
    if srt.exists():
        tok = acceso()
        meta = {"snippet": {"videoId": vid, "language": "en", "name": "English"}}
        r = requests.post("https://www.googleapis.com/upload/youtube/v3/captions", params={"part": "snippet", "uploadType": "multipart"},
                          headers=cab(tok), files={"metadata": (None, json.dumps(meta), "application/json"), "file": ("sub.srt", srt.read_bytes(), "application/octet-stream")}, timeout=120)
        print("  subtítulos:", "✓" if r.status_code == 200 else f"no ({r.status_code})")


def estado(vid: str) -> None:
    j = requests.get(f"{API}/videos", params={"part": "status,processingDetails,snippet", "id": vid}, headers=cab(acceso()), timeout=30).json()
    for i in j.get("items", []):
        print(i["snippet"]["title"], "·", i["status"]["privacyStatus"], "·", i["status"].get("uploadStatus"), "·", i.get("processingDetails", {}).get("processingStatus"))


def programar(vid: str, cuando: str) -> None:
    st = {"privacyStatus": "private", "publishAt": cuando, "selfDeclaredMadeForKids": False, "containsSyntheticMedia": False,
          "embeddable": True, "publicStatsViewable": True, "license": "youtube"}
    r = requests.put(f"{API}/videos", params={"part": "status"}, headers=cab(acceso()), json={"id": vid, "status": st}, timeout=30)
    if r.status_code != 200:
        raise SystemExit(f"No se pudo programar: {r.status_code} {r.text[:300]}")
    reg = json.loads(REGISTRO.read_text()) if REGISTRO.exists() else []
    for x in reg:
        if x["video_id"] == vid:
            x["programado"] = cuando
    REGISTRO.write_text(json.dumps(reg, indent=1, ensure_ascii=False))
    print(f"✓ {vid} programado para {cuando}")


def permiso() -> None:
    """Pide un código nuevo para google.com/device y espera (en primer plano) hasta 30 min a que Adam lo autorice."""
    cid = (CRED / "client_id").read_text().strip()
    d = requests.post("https://oauth2.googleapis.com/device/code", data={"client_id": cid, "scope": "https://www.googleapis.com/auth/youtube"}, timeout=30).json()
    print(f"CÓDIGO PARA ADAM: {d['user_code']} en {d['verification_url']}", flush=True)
    fin = time.time() + d["expires_in"]
    while time.time() < fin:
        time.sleep(d.get("interval", 5) + 1)
        j = requests.post(TOKEN_URL, data={"client_id": cid, "client_secret": (CRED / "secreto").read_text().strip(),
                                           "device_code": d["device_code"], "grant_type": "urn:ietf:params:oauth:grant-type:device_code"}, timeout=30).json()
        if "refresh_token" in j:
            (CRED / "token.json").write_text(json.dumps({"refresh_token": j["refresh_token"], "obtenido": time.time()}))
            (CRED / "token.json").chmod(0o600)
            print("PERMISO OK"); return
        if j.get("error") not in ("authorization_pending", "slow_down"):
            raise SystemExit(f"ERROR {j.get('error')} {j.get('error_description', '')}")
    raise SystemExit("CADUCADO")


if __name__ == "__main__":
    cmd, *args = sys.argv[1:] or ["canal"]
    {"canal": canal, "short": short, "largo": largo, "estado": estado, "programar": programar, "permiso": permiso}[cmd](*args)
