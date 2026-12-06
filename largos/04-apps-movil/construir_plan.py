"""Construye plan.json del vídeo largo 04 (Every App on Jason's Phone in GTA 6, Explained) desde palabras.json.

  python largos/04-apps-movil/construir_plan.py
"""
import json
import re
from pathlib import Path

B = Path(__file__).parent
P = json.loads((B / "palabras.json").read_text())
LT, PL = "../../videos/oficiales/GTAVI_Launch_Trailer.mp4", "../../videos/oficiales/GTAVI_Pre-Load_Now.mp4"
CL = {"LT05": (LT, 11.95, 14.15), "LT09": (LT, 26.42, 27.78), "LT17": (LT, 39.05, 40.38), "LT18": (LT, 40.48, 42.28),
      "LT21": (LT, 47.02, 48.85), "LT23": (LT, 55.22, 57.02), "LT27": (LT, 63.22, 63.98), "LT30": (LT, 68.58, 72.72),
      "PL02": (PL, 5.25, 6.72), "PL06": (PL, 11.25, 12.62)}
U, V = "ULTIMATE_EDITION_", "VINTAGE_VICE_CITY_PACK_"
NUM = ["ten", "nine", "eight", "seven", "six", "five", "four", "three", "two", "one"]
CL["LT03"] = (LT, 7.02, 9.92); CL["LT14"] = (LT, 35.12, 36.42); CL["LT29"] = (LT, 67.12, 68.48); CL["LT32"] = (LT, 73.85, 76.4)
PUESTOS = [
    ("SNAPMATIC", 1, ["Vice_City_06", "Real_Dimez_02", "Vice_City_05", "LT05", "Lucia_Caminos_02", "Vice_City_25"]),
    ("RYDE ME", 1, ["Vice_City_24", "LT21", "Vice_City_09", "LT23", "Leonida_Keys_01", U + "WYMAN_CAR_COLLECTION_03"]),
    ("SCOOTER BROS", 1, [U + "VAPID_BUGGY_03", "LT17", U + "SAFEHOUSE_VEHICLES_01", U + "GROTTI_CHEETAH_02", "Jason_and_Lucia_19", U + "VAPID_BUGGY_01"]),
    ("BUCKME", 2, ["Jason_and_Lucia_15", "LT14", "Raul_Bautista_01", "Jason_Duval_04", "Vice_City_22", "Vice_City_08"]),
    ("FAMILY SAVINGS", 2, ["Lucia_Caminos_02", "Jason_Duval_04", "LT29", "Vice_City_02", "Lucia_Caminos_01", "Vice_City_03"]),
    ("VICE CITY REAL ESTATE", 2, [U + "SAFEHOUSE_VEHICLES_02", U + "WYMAN_CAR_COLLECTION_01", "Vice_City_24", U + "WYMAN_CAR_COLLECTION_02", "LT18", U + "SAFEHOUSE_VEHICLES_03"]),
    ("THE KEY CLONER", 3, ["Raul_Bautista_03", U + "GROTTI_CHEETAH_04", "LT18", U + "GROTTI_CHEETAH_01", "Port_Gellhorn_03", U + "WYMAN_CAR_COLLECTION_04"]),
    ("WAINK: CAR SCANNER", 3, ["Jason_Duval_04", "LT05", V + "VAPID_STANIER_01", U + "RIDEOUT_CUSTOMS_02", "Jason_Duval_02", U + "GROTTI_CHEETAH_03"]),
    ("TRACKER COLORS", 3, ["Jason_Duval_19", "LT21", V + "VAPID_STANIER_03", "Vice_City_06", U + "WYMAN_CAR_COLLECTION_06", "LT09"]),
    ("WAINK'S SECRET SIDE", 3, ["Vice_City_13", "Real_Dimez_01", "LT32", "Real_Dimez_04", U + "SARAS_SALON_01", "Lucia_Caminos_06", U + "SARAS_SALON_02", V + "EXCLUSIVE_LOOKS_05", U + "SARAS_SALON_03"]),
]
CAPITULOS = ["Getting around", "The money apps", "The crime apps", "Bonus round"]
COLOR_PARTE = {1: "lila", 2: "amarillo", 3: "rosa"}
RESUMEN = ["Vice_City_27", "Jason_Duval_04", U + "GROTTI_CHEETAH_01", "Vice_City_13", "Vice_City_08"]
FINAL = ["Vice_City_08", "LT18", U + "01", "LT23", "Vice_City_26"]

norm = lambda w: re.sub(r"[^a-z0-9]", "", w.lower())


def buscar(frase, desde=0.0):
    f = [norm(x) for x in frase.split()]
    for i in range(len(P) - len(f) + 1):
        if P[i]["s"] >= desde and [norm(P[i + k]["w"]) for k in range(len(f))] == f:
            return P[i]["s"]
    raise SystemExit(f"no encuentro: {frase}")


fin = P[-1]["e"] + 1.5
ini_cap = [buscar(f"Part {w}.") - 0.2 for w in ["one", "two", "three"]] + [buscar("Bonus round.") - 0.2]
ini_p = [buscar(f"Number {NUM[i]}.", ini_cap[0]) - 0.15 for i in range(9)] + [buscar("And number one. Waink's") - 0.15]
ini_res = buscar("So let's put it all on one screen") - 0.2
fin_res = buscar("So, Jason's phone really") - 0.2

escenas, usados = [], {}
FOCOS = [[0.5, 0.5], [0.4, 0.45], [0.6, 0.5], [0.5, 0.4], [0.45, 0.55]]


def tramo(desde, hasta, lista):
    t, k = desde, 0
    while t < hasta - 0.05:
        v = lista[k % len(lista)]
        k += 1
        if v in CL:
            ruta, a, b = CL[v]
            d = min(b - a, 3.6, hasta - t)
            escenas.append({"video": ruta, "inicio": a, "desde": round(t, 3), "hasta": round(t + d, 3), "zoom": [1.0, 1.0]})
        else:
            d = min(4.6, hasta - t)
            if hasta - (t + d) < 1.5:
                d = hasta - t
            n = usados.get(v, 0); usados[v] = n + 1
            z = [1.04, 1.16] if (len(escenas) % 2 == 0) else [1.16, 1.04]
            f0 = FOCOS[(len(escenas) + n) % len(FOCOS)]
            f1 = [min(max(f0[0] + (0.06 if n % 2 else -0.06), 0.3), 0.7), f0[1]]
            escenas.append({"img": f"capturas/{v}.jpg", "desde": round(t, 3), "hasta": round(t + d, 3), "foco": f0, "foco_fin": f1, "zoom": z})
        t += d


def img(v, a, b, foco=(0.5, 0.5), z=(1.0, 1.12), **kw):
    escenas.append({"img": f"capturas/{v}.jpg", "desde": round(a, 3), "hasta": round(b, 3), "foco": list(foco), "foco_fin": [foco[0] + 0.03, foco[1]], "zoom": list(z), **kw})


def clip(v, a, b, **kw):
    ruta, i, f = CL[v]
    escenas.append({"video": ruta, "inicio": i, "desde": round(a, 3), "hasta": round(min(b, a + f - i), 3), "zoom": [1.0, 1.0], **kw})
    if a + f - i < b:
        escenas.append({"video": ruta, "inicio": i, "desde": round(a + f - i, 3), "hasta": round(b, 3), "zoom": [1.0, 1.0]})


# ---------- GANCHO
g_gun, g_open, g_bank = buscar("Not a gun."), buscar("One app opens"), buscar("One is a bank")
g_music, g_never, g_every = buscar("And one of them unlocks"), buscar("The game never tells"), buscar("Here are ten apps")
img("Jason_Duval_04", 0, g_gun - 0.05, (0.5, 0.45), (1.2, 1.02), golpe=True, flash=True)
clip("LT05", g_gun - 0.05, g_open - 0.05, golpe=True, flash=True)
img(U + "GROTTI_CHEETAH_01", g_open - 0.05, g_bank - 0.05, (0.5, 0.55), (1.0, 1.18), golpe=True, flash=True)
clip("LT14", g_bank - 0.05, g_music - 0.05, golpe=True, flash=True)
img("Vice_City_13", g_music - 0.05, g_never - 0.05, (0.5, 0.5), (1.18, 1.02), golpe=True, flash=True)
img(U + "SARAS_SALON_01", g_never - 0.05, g_every - 0.05, (0.5, 0.5), (1.0, 1.15), golpe=True, flash=True)
img("Vice_City_06", g_every - 0.05, ini_cap[0], (0.5, 0.5), (1.12, 1.0), golpe=True, flash=True)
GANCHO_T = [
    {"tipo": "grande", "texto": "NOT A GUN. THE PHONE.", "desde": 0.05, "hasta": g_open - 0.1},
    {"tipo": "grande", "texto": "OPENS LOCKED CARS", "color": "rosa", "desde": g_open, "hasta": g_bank - 0.1},
    {"tipo": "grande", "texto": "A BANK WITH A LIMIT", "color": "amarillo", "desde": g_bank, "hasta": g_music - 0.1},
    {"tipo": "grande", "texto": "SECRET MUSIC + HAIRCUTS", "desde": g_music, "hasta": g_every - 0.1},
    {"tipo": "titulo", "texto": "10 APPS ON JASON'S PHONE", "sub": "EXPLAINED", "desde": g_every + 0.05, "hasta": ini_cap[0] - 0.05},
]
SFX = [[e["desde"], "whoosh"] for e in escenas] + [[c["desde"], "golpe"] for c in GANCHO_T] + [[g_every, "subida"]]

puestos = []
for i, (tit, parte, vis) in enumerate(PUESTOS):
    a = ini_p[i]
    b = ini_p[i + 1] if i + 1 < len(PUESTOS) else ini_cap[3]
    if i + 1 < len(PUESTOS) and parte != PUESTOS[i + 1][1]:
        b = min(b, ini_cap[parte])
    if i == 0 or PUESTOS[i - 1][1] != parte:
        tramo(ini_cap[parte - 1], a, vis[-1:] + vis[-2:-1])
    tramo(a, b, vis)
    puestos.append({"n": f"#{10 - i}", "titulo": f"#{10 - i} · {tit}", "desde": round(a, 3), "hasta": round(b, 3), "color": COLOR_PARTE[parte]})
tramo(ini_cap[3], ini_res, ["LT03", "Jason_Duval_01", U + "SAFEHOUSE_VEHICLES_02", "Jason_Duval_13", "LT09", U + "WYMAN_CAR_COLLECTION_05", "Jason_Duval_04"])
tramo(ini_res, fin_res, RESUMEN)
tramo(fin_res, fin, FINAL)

T = lambda f, d=0: round(buscar(f, d), 3)
tarjetas = list(GANCHO_T)


def P_(texto, frase, fondo="amarillo", dur=5, d=0):
    a = T(frase, d)
    tarjetas.append({"tipo": "pastilla", "texto": texto, "fondo": fondo, "desde": a, "hasta": round(a + dur, 3)})


def L_(titulo, lineas, frase, hasta_frase=None, dur=7, d=0):
    a = T(frase, d)
    b = T(hasta_frase, a) if hasta_frase else a + dur
    tarjetas.append({"tipo": "lista", "titulo": titulo, "lineas": lineas, "desde": a, "hasta": round(b, 3)})


TIPS = ["Use the feed like", "Use Ryde Me when", "So my tip is simple.", None, "Only feed Family Savings", "Choose your first three", None, "Make the scan a", "Red means stop.", None]
TIP_TXT = ["THE FEED = A NEWSPAPER", "LONG TRIP? LET SOMEONE ELSE DRIVE", "REGISTER THE CARS YOU LOVE", None, "BUY A BIGGER WALLET, NOT SAVINGS",
           "PICK YOUR 3 CARS WISELY", None, "SCAN · DECIDE · WALK AWAY", "RED = STOP · YELLOW = THINK · NONE = GO", None]
for i, (f, txt) in enumerate(zip(TIPS, TIP_TXT)):
    if not f:
        continue
    a = T(f, ini_p[i])
    b = ini_p[i + 1] if i + 1 < len(ini_p) else ini_cap[3]
    tarjetas.append({"tipo": "lista", "titulo": f"My tip · #{10 - i}", "lineas": [txt], "desde": a, "hasta": round(min(a + 6.5, b - 0.3), 3)})

P_("YOU CAN LOOK · YOU CAN'T POST", "Jason and Lucia can't post", "rosa", 6, ini_p[0])
P_("THE CLOSEST THING TO FAST TRAVEL", "Ryde Me is the closest", "amarillo", 6, ini_p[1])
L_("Ryde Me", ["1 · Pick a destination", "2 · Call a car", "3 · Watch the ride… or skip it"], "You open the app", "Then you get in", dur=8, d=ini_p[1])
P_("REPAIRS OR DELIVERS YOUR CAR · FOR A FEE", "This app brings your", "amarillo", 6, ini_p[2])
P_("ONLY REGISTERED CARS", "Scooter Bros only works", "rosa", 6, ini_p[2])
P_("CASH IN YOUR POCKET IS NOT SAFE", "the cash in your pocket", "rosa", 6, ini_p[3])
P_("ATM FINDER IN THE APP", "the app even has an ATM", "amarillo", 5, ini_p[3])
L_("Your BuckMe account", ["Has a LIMIT", "Full? New money = PENDING", "Even money from selling cars"], "Your BuckMe account has", dur=9, d=ini_p[3])
L_("Raise the limit", ["1 · Keep playing the story", "2 · Family Savings"], "So how do you raise", dur=8, d=ini_p[3])
L_("Family Savings", ["Raises your limit", "NEVER comes out", "Can't be spent", "Can't be lost (death or arrest)"], "Here's the twist.", dur=10, d=ini_p[4])
P_("NO HOUSES FOR SALE", "And the answer is no.", "rosa", 5, ini_p[5])
P_("GARAGES · UNLOCKS IN CHAPTER 2", "The Vice City Real Estate app unlocks", "amarillo", 6, ini_p[5])
P_("START: ROOM FOR 3 CARS", "you only have room", "rosa", 6, ini_p[5])
L_("How it opens", ["OLD CAR · slim jim", "SOMEONE INSIDE · pull them out", "MODERN CAR · needs the Key Cloner"], "Old cars? A slim", dur=10, d=ini_p[6])
P_("CHAPTER 3 · A JOB FOR RANDY", "You get it in chapter", "amarillo", 5, ini_p[6])
P_("OPENS THE DOOR · NOT THE TRACKER", "Opening the door doesn't", "rosa", 6, ini_p[6])
L_("One Waink scan shows", ["Locked?", "Alarm on?", "GPS tracker?", "How secure it is", "What it could sell for", "Cost to register it"], "In one second it", "It also helps you", d=ini_p[7])
P_("PICK THE LOCK OR SMASH THE WINDOW", "Pick the lock quietly", "amarillo", 5, ini_p[7])
L_("Tracker colors", ["NONE · clean", "YELLOW · register it at Pay and Spray", "RED · keeps sending your location"], "No tracker? Perfect.", "And early in the game", d=ini_p[8])
L_("Red tracker, early game", ["Can't register it", "Can't sell it", "Can't store it"], "And early in the game", dur=7, d=ini_p[8])
P_("SCAN 1 POSTER · THE VAULT RADIO", "Scan it with Waink, and you unlock", "amarillo", 6, ini_p[9])
P_("DJ PRETZEL · ELECTRONIC & HOUSE", "The Vault Radio, hosted", "rosa", 5, ini_p[9])
P_("THE SNIPER OF LA PERLE · 4 POSTERS", "There's a second secret", "amarillo", 6, ini_p[9])
P_("STYLE MAGAZINES = NEW LOOKS", "Scan them with Waink, and you unlock new", "rosa", 6, ini_p[9])
P_("ROCKSTAR NEVER EXPLAINED IT", "Rockstar never published", "amarillo", 5, ini_p[9])
P_("NO FIRST-PERSON MODE AT LAUNCH", "there was no first-person mode", "rosa", 5, ini_cap[3])
P_("PATCHED · FOUND AGAIN IN < 1 DAY", "And less than a day", "amarillo", 6, ini_cap[3])
L_("Jason's phone", ["Snapmatic · look, never post", "Ryde Me · fast travel", "Scooter Bros · your car back", "BuckMe + Family Savings · money", "Real Estate · garages", "Key Cloner · modern cars", "Waink · scan + secrets"], "So let's put it all", "So, Jason's phone")

plan = {"voz": "voz.mp3", "palabras": "palabras.json", "salida": "VCDT_L04_Phone_Apps.mp4", "duracion": round(fin, 2), "bpm": 100, "musica": 0.09,
        "musica_gancho": 0.26, "gancho_hasta": round(ini_cap[0], 2), "sfx": SFX, "escenas": escenas, "secretos": puestos,
        "capitulos": [{"num": i + 1, "titulo": c, "desde": round(ini_cap[i], 3)} for i, c in enumerate(CAPITULOS)],
        "tarjetas": tarjetas}
(B / "plan.json").write_text(json.dumps(plan, indent=1, ensure_ascii=False))
print(f"{len(escenas)} escenas, {fin / 60:.1f} min; imágenes distintas {len(usados)}; clips {sum('video' in e for e in escenas)}")
cap = [(0, "Intro")] + [(ini_p[i], f"#{10 - i} {PUESTOS[i][0].title().replace('Waink', 'Waink').replace('Buckme', 'BuckMe').replace("'S ", "'s ")}") for i in range(10)]
cap += [(ini_cap[3], "Bonus: the phone's secret camera"), (ini_res, "All 10 apps on one screen")]
txt = "\n".join(f"{int(x // 60)}:{int(x % 60):02d} {t}" for x, t in sorted(cap))
(B / "capitulos.txt").write_text(txt + "\n")
print(txt)
