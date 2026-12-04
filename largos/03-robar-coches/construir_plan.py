"""Construye plan.json del vídeo largo 03 (10 Things GTA 6 Never Tells You About Stealing Cars) desde palabras.json.

  python largos/03-robar-coches/construir_plan.py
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
PUESTOS = [
    ("NO DEALERSHIPS", 1, [U + "WYMAN_CAR_COLLECTION_01", "LT18", "Vice_City_24", U + "GROTTI_CHEETAH_01", "LT09", "Vice_City_09", U + "WYMAN_CAR_COLLECTION_02"]),
    ("THE WAINK APP", 1, ["Jason_Duval_04", "LT05", U + "GROTTI_CHEETAH_04", "Raul_Bautista_02", U + "RIDEOUT_CUSTOMS_02", "Vice_City_24"]),
    ("LOCKS & IMMOBILIZERS", 1, [V + "VAPID_STANIER_01", U + "VAPID_BUGGY_03", "Jason_and_Lucia_19", U + "GROTTI_CHEETAH_03", "Jason_Duval_02", U + "WYMAN_CAR_COLLECTION_03"]),
    ("THE KEY CLONER", 1, [U + "GROTTI_CHEETAH_02", "Raul_Bautista_03", "LT17", U + "GROTTI_CHEETAH_04", "Port_Gellhorn_03", U + "WYMAN_CAR_COLLECTION_04"]),
    ("TRACKER COLORS", 2, ["Jason_Duval_19", "Vice_City_06", U + "WYMAN_CAR_COLLECTION_06", "LT21", "Jason_and_Lucia_20", U + "GROTTI_CHEETAH_01"]),
    ("SUPERCARS HATE SLOW", 2, [U + "GROTTI_CHEETAH_02", "LT21", "Vice_City_06", "Jason_Duval_18", U + "GROTTI_CHEETAH_03", "LT30"]),
    ("COPS REMEMBER", 2, ["LT21", "Vice_City_06", U + "VICE_CITY_STYLE_02", V + "EXCLUSIVE_LOOKS_05", U + "VICE_CITY_STYLE_04", U + "SARAS_SALON_01", "Vice_City_22"]),
    ("WHO BUYS IT", 3, ["Port_Gellhorn_01", U + "RIDEOUT_CUSTOMS_03", "Port_Gellhorn_04", U + "RIDEOUT_CUSTOMS_01", "Vice_City_22", "Raul_Bautista_01", "Vice_City_08"]),
    ("KEEPING A CAR", 3, [U + "SAFEHOUSE_VEHICLES_01", U + "WYMAN_CAR_COLLECTION_01", "LT18", U + "VAPID_BUGGY_01", U + "VAPID_GANADO_RETRO_BUILD_01", "Vice_City_24", V + "02"]),
    ("THE CHEAP CAR WINS", 3, [V + "VAPID_STANIER_01", "LT09", V + "VAPID_STANIER_03", U + "WYMAN_CAR_COLLECTION_05", V + "VAPID_STANIER_04", U + "GROTTI_CHEETAH_03"]),
]
CAPITULOS = ["Before you touch the car", "While you drive", "Money or keep it", "Bonus round"]
COLOR_PARTE = {1: "lila", 2: "rosa", 3: "amarillo"}
BONUS = [U + "WYMAN_CAR_COLLECTION_02", U + "VAPID_BUGGY_04", U + "WYMAN_CAR_COLLECTION_04", U + "SAFEHOUSE_VEHICLES_02", "Jason_Duval_01", "Jason_Duval_13", "PL02"]
RESUMEN = ["Vice_City_27", U + "GROTTI_CHEETAH_01", "Port_Gellhorn_01", "Vice_City_08"]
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
ini_p = [buscar(f"Number {NUM[i]}.", ini_cap[0]) - 0.15 for i in range(9)] + [buscar("And number one. The best") - 0.15]
ini_res = buscar("So let's put the whole system") - 0.2
fin_res = buscar("So, ten things GTA") - 0.2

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
g_one, g_cops, g_start = buscar("Not one."), buscar("But some cars call"), buscar("Some won't even start.")
g_best, g_ten = buscar("And the best car"), buscar("Here are ten things")
img(U + "WYMAN_CAR_COLLECTION_01", 0, g_one - 0.05, (0.5, 0.5), (1.2, 1.02), golpe=True, flash=True)
img(U + "GROTTI_CHEETAH_01", g_one - 0.05, g_cops - 0.05, (0.5, 0.55), (1.0, 1.18), golpe=True, flash=True)
clip("LT21", g_cops - 0.05, g_start - 0.05, golpe=True, flash=True)
img(U + "VAPID_BUGGY_03", g_start - 0.05, g_best - 0.05, (0.5, 0.5), (1.18, 1.02), golpe=True, flash=True)
img(V + "VAPID_STANIER_01", g_best - 0.05, g_best + 2.2, (0.5, 0.5), (1.0, 1.15), golpe=True)
clip("LT18", g_best + 2.2, g_ten - 0.05, golpe=True, flash=True)
img("Vice_City_24", g_ten - 0.05, ini_cap[0], (0.5, 0.5), (1.12, 1.0), golpe=True, flash=True)
GANCHO_T = [
    {"tipo": "grande", "texto": "NO CAR DEALERSHIPS", "desde": 0.05, "hasta": g_cops - 0.1},
    {"tipo": "grande", "texto": "SOME CARS CALL THE COPS", "color": "rosa", "desde": g_cops, "hasta": g_start - 0.1},
    {"tipo": "grande", "texto": "SOME WON'T EVEN START", "color": "amarillo", "desde": g_start, "hasta": g_best - 0.1},
    {"tipo": "grande", "texto": "NOT THE CAR YOU THINK", "desde": g_best + 0.1, "hasta": g_ten - 0.1},
    {"tipo": "titulo", "texto": "10 THINGS GTA 6 NEVER TELLS YOU", "sub": "ABOUT STEALING CARS", "desde": g_ten + 0.05, "hasta": ini_cap[0] - 0.05},
]
SFX = [[e["desde"], "whoosh"] for e in escenas] + [[c["desde"], "golpe"] for c in GANCHO_T] + [[g_ten, "subida"]]

puestos = []
for i, (tit, parte, vis) in enumerate(PUESTOS):
    a = ini_p[i]
    b = ini_p[i + 1] if i + 1 < len(PUESTOS) else ini_cap[3]
    if i + 1 < len(PUESTOS) and parte != PUESTOS[i + 1][1]:
        b = min(b, ini_cap[parte])
    if i == 0 or PUESTOS[i - 1][1] != parte:
        tramo(ini_cap[parte - 1], a, vis[-1:])
    tramo(a, b, vis)
    puestos.append({"n": f"#{10 - i}", "titulo": f"#{10 - i} · {tit}", "desde": round(a, 3), "hasta": round(b, 3), "color": COLOR_PARTE[parte]})
b2, b3 = buscar("The second one is", ini_cap[3]) - 0.2, buscar("And the third one", ini_cap[3]) - 0.2
tramo(ini_cap[3], b2, [U + "WYMAN_CAR_COLLECTION_02", U + "WYMAN_CAR_COLLECTION_04", U + "VAPID_BUGGY_04", "Vice_City_24"])
tramo(b2, b3, [V + "VAPID_STANIER_03", U + "RIDEOUT_CUSTOMS_02", U + "VAPID_BUGGY_03"])
tramo(b3, ini_res, ["Jason_Duval_01", U + "SAFEHOUSE_VEHICLES_02", "PL02", "LT21"])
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


TIPS = ["Stop thinking of cars", "Make the scan a", "Early in the game, look", "Use the cloner for", "Treat red like a",
        "If you really want", "Keep a spare outfit", "Match the car to", "Choose your first three"]
TIP_TXT = ["EVERY PARKED CAR = A PRICE TAG", "SCAN · DECIDE · WALK AWAY", "OLD CARS & CARS WITH SOMEONE INSIDE",
           "CLONE ONLY THE CARS YOU WANT", "RED = STOP · YELLOW = THINK · NONE = GO", "OPEN ROAD · NEVER BRAKE",
           "CHANGE CAR + CHANGE CLOTHES", "MATCH THE CAR TO THE BUYER", "PICK YOUR 3 CARS WISELY"]
for i, (f, txt) in enumerate(zip(TIPS, TIP_TXT)):
    a = T(f, ini_p[i])
    b = ini_p[i + 1] if i + 1 < len(ini_p) else ini_cap[3]
    tarjetas.append({"tipo": "lista", "titulo": f"My tip · #{10 - i}", "lineas": [txt], "desde": a, "hasta": round(min(a + 6.5, b - 0.3), 3)})

P_("NO DEALERSHIP · YOU STEAL EVERY CAR", "In Leonida there is", "rosa", 6, ini_p[0])
L_("WAINK scan shows", ["Locked?", "Alarm on?", "Tracker inside?", "What it's worth", "Cost to register it"], "In one second, it", "It even tells you", d=ini_p[1])
P_("PICK THE LOCK OR SMASH THE WINDOW", "It even tells you how", "amarillo", 5, ini_p[1])
P_("NO MORE ONE-BUTTON HOTWIRE", "Rockstar says GTA 6", "rosa", 6, ini_p[2])
L_("How it opens", ["OLD CAR · slim jim", "SOMEONE INSIDE · pull them out", "MODERN CAR · immobilizer = no start"], "Older cars are easy.", "That's why so many", d=ini_p[2])
P_("CHAPTER 3 · A JOB FOR RANDY", "You get it in chapter", "amarillo", 5, ini_p[3])
P_("OPENS THE LOCK · NOT THE TRACKER", "The Key Cloner opens the", "rosa", 6, ini_p[3])
L_("Tracker colors", ["NONE · clean", "YELLOW · standard: you can deal with it", "RED · advanced: pings your location"], "No tracker? Perfect.", "And early in the game", d=ini_p[4])
L_("Red tracker, early game", ["Can't register it", "Can't sell it", "Can't store it"], "And early in the game", dur=7, d=ini_p[4])
P_("SLOW DOWN = THE CAR CALLS THE COPS", "And if you slow down", "rosa", 6, ini_p[5])
L_("Police only come if a crime is", ["SEEN", "REPORTED", "or sets off an ALARM"], "A crime has to be", "So the quiet steal", d=ini_p[6])
P_("COPS REMEMBER YOUR CAR & CLOTHES", "the cops remember the car", "amarillo", 6, ini_p[6])
P_("MASKS HELP · CAMERAS ARE WITNESSES", "A mask limits what", "rosa", 6, ini_p[6])
L_("Who buys it", ["NO TRACKER · Moses (ch. 2) · ~$1,000", "NONE or YELLOW · Pay and Spray", "RED · Randy (Vice City)"], "First, Moses, in Port", "So before you steal", d=ini_p[7])
L_("Keeping a car", ["Register it · Moses · chapter 2", "Only cars with NO tracker", "3 cars at the start · buy garages", "1st registration: FREE"], "If you want to keep", "Save it for something", d=ini_p[8])
P_("SCOOTER BROS · ONLY REGISTERED CARS", "open the Scooter Bros app", "amarillo", 6, ini_p[8])
L_("Cheap car vs supercar", ["Slim jim vs Key Cloner", "No tracker vs red tracker", "Moses buys it vs nobody (early)", "Quiet vs calls the cops"], "It opens with a slim", "So the flashiest car", d=ini_p[9])
P_("THE BORING CAR IS THE SMART CAR", "The boring car is", "rosa", 6, ini_p[9])
P_("GREEN MAIBATSU PENUMBRA FF · VESPUCCI ISLAND", "there's a green Maibatsu", "amarillo", 6, ini_cap[3])
P_("OPEN THE TRUNK: A SNAKE", "But be careful with the", "rosa", 5, ini_cap[3])
P_("A CAT IN A STOLEN CAR ATTACKS YOU", "It growls, and it", "rosa", 5, ini_cap[3])
P_("SQUARE (PS) · X (XBOX) = DOOR SLAM", "press square on PlayStation", "amarillo", 6, ini_cap[3])
L_("The whole system", ["1 · SCAN with WAINK", "2 · Check the tracker color", "NONE: Moses: sell or keep", "YELLOW: Pay and Spray", "RED: Randy (+ Key Cloner)", "Seen? Change car + clothes"], "So let's put the whole", "So, ten things")

plan = {"voz": "voz.mp3", "palabras": "palabras.json", "salida": "VCDT_L03_Stealing_Cars.mp4", "duracion": round(fin, 2), "bpm": 100, "musica": 0.09,
        "musica_gancho": 0.26, "gancho_hasta": round(ini_cap[0], 2), "sfx": SFX, "escenas": escenas, "secretos": puestos,
        "capitulos": [{"num": i + 1, "titulo": c, "desde": round(ini_cap[i], 3)} for i, c in enumerate(CAPITULOS)],
        "tarjetas": tarjetas}
(B / "plan.json").write_text(json.dumps(plan, indent=1, ensure_ascii=False))
print(f"{len(escenas)} escenas, {fin / 60:.1f} min; imágenes distintas {len(usados)}; clips {sum('video' in e for e in escenas)}")
cap = [(0, "Intro")] + [(ini_p[i], f"#{10 - i} {PUESTOS[i][0].title().replace('Waink', 'WAINK')}") for i in range(10)]
cap += [(ini_cap[3], "Bonus: 3 hidden car secrets"), (ini_res, "The whole system on one screen")]
txt = "\n".join(f"{int(x // 60)}:{int(x % 60):02d} {t}" for x, t in sorted(cap))
(B / "capitulos.txt").write_text(txt + "\n")
print(txt)
