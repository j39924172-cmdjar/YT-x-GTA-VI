"""Construye plan.json del vídeo largo 05 (Every Real Place, Team and Brand GTA 6 Parodies) desde palabras.json.

  python largos/05-parodias/construir_plan.py
"""
import json
import re
from pathlib import Path

B = Path(__file__).parent
P = json.loads((B / "palabras.json").read_text())
LT, PL = "../../videos/oficiales/GTAVI_Launch_Trailer.mp4", "../../videos/oficiales/GTAVI_Pre-Load_Now.mp4"
CL = {"LT03": (LT, 7.02, 9.92), "LT05": (LT, 11.95, 14.15), "LT09": (LT, 26.42, 27.78), "LT14": (LT, 35.12, 36.42),
      "LT17": (LT, 39.05, 40.38), "LT18": (LT, 40.48, 42.28), "LT21": (LT, 47.02, 48.85), "LT23": (LT, 55.22, 57.02),
      "LT27": (LT, 63.22, 63.98), "LT29": (LT, 67.12, 68.48), "LT30": (LT, 68.58, 72.72), "LT32": (LT, 73.85, 76.4),
      "LT02": (LT, 2.72, 4.9), "LT20": (LT, 59.95, 62.0), "PL02": (PL, 5.25, 6.72), "PL06": (PL, 11.25, 12.62)}
NUM = ["one", "two", "three", "four", "five", "six", "seven", "eight"]
PARTES = [
    ("THE STATE · LEONIDA = FLORIDA", "lila", ["Vice_City_01", "LT30", "Mount_Kalaga_National_Park_04", "Mount_Kalaga_National_Park_02", "LT02", "Mount_Kalaga_National_Park_01", "Mount_Kalaga_National_Park_06"]),
    ("THE TOWNS · AMBROSIA", "amarillo", ["Ambrosia_02", "Ambrosia_04", "LT17", "Ambrosia_01", "Ambrosia_05", "LT09"]),
    ("THE WILD SIDE · GRASSRIVERS & KEYS", "rosa", ["Grassrivers_08", "Grassrivers_03", "LT23", "Grassrivers_01", "Leonida_Keys_01", "Leonida_Keys_03", "Grassrivers_04", "Leonida_Keys_05", "Leonida_Keys_02"]),
    ("THE CITY · VICE CITY", "lila", ["Vice_City_08", "Vice_City_27", "LT21", "Vice_City_26", "Vice_City_05", "LT05", "Vice_City_03", "Vice_City_15", "Vice_City_02"]),
    ("THE TEAM · MANATEES", "amarillo", ["Vice_City_09", "LT18", "Vice_City_24", "LT14", "Vice_City_22"]),
    ("THE BRANDS · ALL FAKE", "rosa", ["Vice_City_22", "LT29", "Real_Dimez_02", "Jason_Duval_04", "LT27", "Port_Gellhorn_04", "Vice_City_13"]),
    ("THE REAL SHOP", "amarillo", ["Vice_City_24", "LT32", "Vice_City_15", "PL06", "Vice_City_26"]),
    ("THE PEOPLE · US", "lila", ["Jason_and_Lucia_15", "LT03", "Vice_City_05", "LT20", "Vice_City_09", "PL02", "Real_Dimez_02"]),
]
BONUS = ["Vice_City_08", "LT30", "Vice_City_13", "PL02", "Vice_City_01"]
RESUMEN = ["Mount_Kalaga_National_Park_04", "Ambrosia_04", "Grassrivers_08", "Leonida_Keys_01", "Vice_City_27", "Vice_City_24", "Jason_and_Lucia_15"]
FINAL = ["Vice_City_08", "LT30", "Vice_City_26"]

norm = lambda w: re.sub(r"[^a-z0-9]", "", w.lower())


def buscar(frase, desde=0.0):
    f = [norm(x) for x in frase.split()]
    for i in range(len(P) - len(f) + 1):
        if P[i]["s"] >= desde and [norm(P[i + k]["w"]) for k in range(len(f))] == f:
            return P[i]["s"]
    raise SystemExit(f"no encuentro: {frase}")


fin = P[-1]["e"] + 1.5
ini = [buscar(f"Part {w}.") - 0.2 for w in NUM]
ini_bonus = buscar("Bonus round.") - 0.2
ini_res = buscar("So let's put it all together.") - 0.2
fin_res = buscar("So yes. Everything in") - 0.2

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
    usados[v] = usados.get(v, 0) + 1
    escenas.append({"img": f"capturas/{v}.jpg", "desde": round(a, 3), "hasta": round(b, 3), "foco": list(foco), "foco_fin": [foco[0] + 0.03, foco[1]], "zoom": list(z), **kw})


def clip(v, a, b, **kw):
    ruta, i, f = CL[v]
    escenas.append({"video": ruta, "inicio": i, "desde": round(a, 3), "hasta": round(min(b, a + f - i), 3), "zoom": [1.0, 1.0], **kw})
    if a + f - i < b:
        escenas.append({"video": ruta, "inicio": i, "desde": round(a + f - i, 3), "hasta": round(b, 3), "zoom": [1.0, 1.0]})


# ---------- GANCHO
g_state, g_soda, g_rock, g_last, g_here = buscar("The state. The cities."), buscar("The soda."), buscar("Rockstar built a whole"), buscar("And the last one"), buscar("Here's every real thing")
clip("LT30", 0, g_state - 0.05, golpe=True, flash=True)
img("Mount_Kalaga_National_Park_04", g_state - 0.05, g_soda - 0.05, (0.5, 0.5), (1.18, 1.02), golpe=True, flash=True)
img("Vice_City_22", g_soda - 0.05, g_rock - 0.05, (0.5, 0.5), (1.0, 1.15), golpe=True, flash=True)
img("Vice_City_08", g_rock - 0.05, g_last - 0.05, (0.5, 0.5), (1.15, 1.0), golpe=True, flash=True)
clip("LT03", g_last - 0.05, g_here - 0.05, golpe=True, flash=True)
img("Vice_City_01", g_here - 0.05, ini[0], (0.5, 0.5), (1.12, 1.0), golpe=True, flash=True)
GANCHO_T = [
    {"tipo": "grande", "texto": "EVERYTHING IS A JOKE", "desde": 0.05, "hasta": g_state - 0.1},
    {"tipo": "grande", "texto": "THE STATE · THE CITIES · THE TEAM", "color": "amarillo", "desde": g_state, "hasta": g_rock - 0.1},
    {"tipo": "grande", "texto": "A WHOLE FAKE FLORIDA", "color": "rosa", "desde": g_rock, "hasta": g_last - 0.1},
    {"tipo": "grande", "texto": "THE LAST ONE IS ABOUT YOU", "desde": g_last, "hasta": g_here - 0.1},
    {"tipo": "titulo", "texto": "EVERY REAL THING GTA 6 PARODIES", "sub": "PLACES · TEAMS · BRANDS", "desde": g_here + 0.05, "hasta": ini[0] - 0.05},
]
SFX = [[e["desde"], "whoosh"] for e in escenas] + [[c["desde"], "golpe"] for c in GANCHO_T] + [[g_here, "subida"]]

secretos = []
cortes = ini + [ini_bonus]
for i, (tit, color, vis) in enumerate(PARTES):
    a, b = cortes[i], cortes[i + 1]
    tramo(a, b, vis)
    secretos.append({"n": f"{i + 1}", "titulo": tit, "desde": round(a, 3), "hasta": round(b, 3), "color": color})
tramo(ini_bonus, ini_res, BONUS)
secretos.append({"n": "+", "titulo": "BONUS · THE FIRST VICE CITY", "desde": round(ini_bonus, 3), "hasta": round(ini_res, 3), "color": "rosa"})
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


P_("ROCKSTAR: \"THE SUNSHINE STATE\"", "They call Leonida", "amarillo", 6, ini[0])
P_("SUNSHINE STATE = FLORIDA", "Sunshine State is the real", "rosa", 5, ini[0])
L_("Real Florida's highest point", ["Britton Hill", "345 ft · 105 m", "Lowest high point of all 50 states"], "The highest point in the whole state", dur=9, d=ini[0])
P_("FLORIDA: NO MOUNTAINS · LEONIDA: MOUNT KALAGA", "So Florida has no mountains.", "amarillo", 6, ini[0])
P_("ALLIED CRYSTAL SUGAR REFINERY", "And it has a sugar refinery", "amarillo", 6, ini[1])
L_("Real Florida · Clewiston", ["\"America's Sweetest Town\"", "A huge sugar refinery", "Cane burned Oct–Mar", "Locals call it \"black snow\""], "Near Lake Okeechobee", dur=12, d=ini[1])
P_("ROCKSTAR NEVER CONFIRMED IT", "Rockstar has never said Ambrosia", "rosa", 5, ini[1])
L_("The name is a clue", ["Everglades = \"River of Grass\"", "Marjory Stoneman Douglas · 1947", "River of Grass = GRASSRIVERS"], "The real Everglades in Florida", dur=11, d=ini[2])
P_("SEVEN MILE BRIDGE · ~6.8 MILES", "One of the most famous bridges", "amarillo", 6, ini[2])
L_("Fans matched", ["Airport = Miami International", "Hotel Dixon = Hotel Victor, Ocean Drive", "20 landmarks mapped (Miami New Times)"], "Vice City International Airport", dur=11, d=ini[3])
P_("INSPIRATIONS · NOT COPIES", "Most of these are inspirations", "rosa", 6, ini[3])
P_("\"THE SUN AND FUN CAPITAL OF AMERICA\"", "we're a long way from", "amarillo", 6, ini[3])
L_("Manatees vs Dolphins", ["Orange + turquoise", "A sea animal from Miami", "Dolphins = MANATEES"], "Their colors are orange", dur=10, d=ini[4])
P_("REAL JERSEY · $69.99", "Rockstar sells their jersey", "amarillo", 6, ini[4])
L_("Every brand is fake", ["eCola = Coca-Cola", "Pißwasser = cheap beer", "Snapmatic = Instagram", "Ryde Me = Uber", "Weazel News = cable news"], "The cola is eCola.", "Here's what's interesting.", d=ini[5])
P_("TAKE-TWO: NO REAL ADS", "Take-Two's boss, Strauss Zelnick", "rosa", 6, ini[5])
P_("\"ALL THE BRANDS ARE MADE UP\"", "all the brands are made up", "amarillo", 6, ini[5])
P_("$399 · THE GAME IS NOT INSIDE", "It costs three hundred", "rosa", 7, ini[6])
L_("Panini · Dec 18", ["Fictional athletes", "Packs of 4 · base set of 70", "Gold legend card: only 1 in the world"], "And on December eighteenth", dur=12, d=ini[6])
P_("DRIVERS YELL BACK", "the driver rolls down", "rosa", 5, ini[7])
P_("\"A FUNNY VERSION OF THE WORLD WE ALL LIVE IN TODAY\"", "a funny version of the world", "amarillo", 8, ini[7])
P_("IT'S NOT FLORIDA. IT'S US.", "It's not Florida they're", "rosa", 6, ini[7])
L_("The portal", ["12 substations", "Turtle Head · Reactor 2 · at night", "Malibu Club · PS2 graphics", "Tommy Vercetti's shirt"], "Somewhere in Leonida, there", dur=16, d=ini_bonus)
L_("Every real thing", ["Leonida = Florida (+1 mountain)", "Ambrosia = Sweetest Town", "Grassrivers = River of Grass", "Leonida Keys = Florida Keys", "Vice City = Miami (remixed)", "Manatees = Dolphins", "Brands = fake on purpose", "Angry people = us"], "So let's put it all together.", "So yes. Everything in")

plan = {"voz": "voz.mp3", "palabras": "palabras.json", "salida": "VCDT_L05_Every_Real_Thing.mp4", "duracion": round(fin, 2), "bpm": 100, "musica": 0.09,
        "musica_gancho": 0.26, "gancho_hasta": round(ini[0], 2), "sfx": SFX, "escenas": escenas, "secretos": secretos,
        "capitulos": [{"num": i + 1, "titulo": t.split(" · ")[0].title(), "desde": round(ini[i], 3)} for i, (t, _, _) in enumerate(PARTES)],
        "tarjetas": tarjetas}
(B / "plan.json").write_text(json.dumps(plan, indent=1, ensure_ascii=False))
print(f"{len(escenas)} escenas, {fin / 60:.1f} min; imágenes distintas {len(usados)}; clips {sum('video' in e for e in escenas)}")
NOMBRES = ["The state: Leonida is Florida", "The towns: Ambrosia", "The wild side: Grassrivers and the Keys", "The city: Vice City vs Miami",
           "The team: Manatees vs Dolphins", "The brands: all fake on purpose", "The real shop", "The people: the biggest parody"]
cap = [(0, "Intro")] + [(ini[i], NOMBRES[i]) for i in range(8)] + [(ini_bonus, "Bonus: the first Vice City"), (ini_res, "Everything on one screen")]
txt = "\n".join(f"{int(x // 60)}:{int(x % 60):02d} {t}" for x, t in sorted(cap))
(B / "capitulos.txt").write_text(txt + "\n")
print(txt)
