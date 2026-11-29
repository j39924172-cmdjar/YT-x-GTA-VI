"""Construye plan.json del vídeo largo 02 (Every Way to Make Money in GTA 6, Ranked) desde palabras.json.

  python largos/02-dinero-ranking/construir_plan.py
"""
import json
import re
from pathlib import Path

B = Path(__file__).parent
P = json.loads((B / "palabras.json").read_text())
LT, PL = "../../videos/oficiales/GTAVI_Launch_Trailer.mp4", "../../videos/oficiales/GTAVI_Pre-Load_Now.mp4"
CL = {"LT02": (LT, 2.72, 6.92), "LT03": (LT, 7.02, 9.92), "LT04": (LT, 10.02, 11.85), "LT05": (LT, 11.95, 14.15),
      "LT06": (LT, 14.25, 15.12), "LT09": (LT, 26.42, 27.78), "LT10": (LT, 27.88, 29.35), "LT12": (LT, 32.85, 33.58),
      "LT13": (LT, 33.68, 35.02), "LT14": (LT, 35.12, 36.42), "LT17": (LT, 39.05, 40.38), "LT18": (LT, 40.48, 42.28),
      "LT21": (LT, 47.02, 48.85), "LT23": (LT, 55.22, 57.02), "LT24": (LT, 57.12, 58.45), "LT25": (LT, 58.55, 59.85),
      "LT26": (LT, 59.95, 63.12), "LT27": (LT, 63.22, 63.98), "LT29": (LT, 67.12, 68.48), "LT30": (LT, 68.58, 72.72),
      "LT32": (LT, 73.85, 76.4), "PL02": (PL, 5.25, 6.72), "PL04": (PL, 9.08, 10.05), "PL05": (PL, 10.15, 11.15),
      "PL06": (PL, 11.25, 12.62)}
UE = "ULTIMATE_EDITION_"
NUM = ["eleven", "ten", "nine", "eight", "seven", "six", "five", "four", "three", "two", "one"]
# título, parte (1-4), visuales
PUESTOS = [
    ("FISHING", 1, ["LT06", "Leonida_Keys_01", "LT12", "Leonida_Keys_04", "LT02", "Leonida_Keys_05"]),
    ("THE MONEY CHEAT", 1, ["VINTAGE_VICE_CITY_WEAPON_PATTERN_01", "LT25", "Raul_Bautista_02", "Jason_Duval_04", "Cal_Hampton_03"]),
    ("ROBBING STORES", 1, [UE + "PTT_STORE_01", "PL04", "Jason_Duval_18", "LT21", "Vice_City_22", "PL05"]),
    ("THE PARROT", 2, ["Leonida_Keys_02", "LT02", "Leonida_Keys_03", "Leonida_Keys_07", "LT06"]),
    ("HUNTING", 2, ["Grassrivers_03", "LT10", "Mount_Kalaga_National_Park_02", "Grassrivers_08", "Mount_Kalaga_National_Park_05", "Grassrivers_07"]),
    ("TREASURE DIVING", 2, ["PL06", "Leonida_Keys_05", "LT04", "LT12", "Leonida_Keys_01", "LT06"]),
    ("STOLEN CARS", 3, [UE + "GROTTI_CHEETAH_01", "LT17", "Jason_Duval_04", UE + "GROTTI_CHEETAH_02", "Port_Gellhorn_01", "LT21",
                        UE + "RIDEOUT_CUSTOMS_01", "LT18", UE + "SAFEHOUSE_VEHICLES_01", UE + "GROTTI_CHEETAH_03"]),
    ("ILLEGAL OPERATIONS", 3, ["Brian_Heder_01", "LT10", "Brian_Heder_04", "LT13", "Boobie_Ike_02", "Brian_Heder_02", "DreQuan_Priest_01"]),
    ("JEWELRY STORES", 4, ["Lucia_Caminos_12", "LT29", "Jason_and_Lucia_14", "LT09", "Lucia_Caminos_03", "Vice_City_15"]),
    ("BANKS", 4, ["LT14", "Jason_and_Lucia_15", "LT26", "Raul_Bautista_02", "LT13", "Boobie_Ike_01", "LT21"]),
    ("THE BIG BANK VAULTS", 4, ["LT26", "Jason_and_Lucia_16", "LT14", "LT30", "Raul_Bautista_01", "LT17", "Jason_and_Lucia_17"]),
]
CAPITULOS = ["Don't bother", "Pocket money", "Real money", "Get rich", "Keep your money"]
COLOR_PARTE = {1: "lila", 2: "amarillo", 3: "rosa", 4: "morado"}
REGLA = ["Jason_Duval_05", "LT05", "Vice_City_24", "Lucia_Caminos_05", "LT29", "Jason_and_Lucia_20", "Vice_City_27"]
FINAL = ["Vice_City_08", "LT32", UE + "01", "Jason_and_Lucia_16", "LT23", "Vice_City_08"]

norm = lambda w: re.sub(r"[^a-z0-9]", "", w.lower())


def buscar(frase, desde=0.0):
    f = [norm(x) for x in frase.split()]
    for i in range(len(P) - len(f) + 1):
        if P[i]["s"] >= desde and [norm(P[i + k]["w"]) for k in range(len(f))] == f:
            return P[i]["s"]
    raise SystemExit(f"no encuentro: {frase}")


fin = P[-1]["e"] + 1.5
ini_cap = [buscar(f"Part {w}.") - 0.2 for w in ["one", "two", "three", "four"]] + [buscar("Before we finish, the rule") - 0.2]
ini_p = [buscar(f"Number {NUM[i]}.", ini_cap[0]) - 0.15 for i in range(10)] + [buscar("And number one. The big") - 0.15]
fin_rank = buscar("So let's put the whole list") - 0.2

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


# ---------- GANCHO: cortes de ~1 s, golpes de zoom, destellos y textos enormes
g_par, g_bank, g_big = buscar("A talking parrot"), buscar("Bank cash can't"), buscar("And the biggest money")
g_rank, g_rule = buscar("I ranked eleven ways"), buscar("And the rule that")
def img(v, a, b, foco=(0.5, 0.5), z=(1.0, 1.12), **kw):
    escenas.append({"img": f"capturas/{v}.jpg", "desde": round(a, 3), "hasta": round(b, 3), "foco": list(foco), "foco_fin": [foco[0] + 0.03, foco[1]], "zoom": list(z), **kw})
def clip(v, a, b, **kw):
    ruta, i, f = CL[v]
    escenas.append({"video": ruta, "inicio": i, "desde": round(a, 3), "hasta": round(min(b, a + f - i), 3), "zoom": [1.0, 1.0], **kw})
    if a + f - i < b:
        escenas.append({"video": ruta, "inicio": i, "desde": round(a + f - i, 3), "hasta": round(b, 3), "zoom": [1.0, 1.0]})
clip("LT06", 0, 0.85, golpe=True, flash=True)
img("Leonida_Keys_01", 0.85, g_par - 0.05, (0.6, 0.5), (1.2, 1.02), golpe=True)
img("Leonida_Keys_02", g_par - 0.05, g_bank - 0.05, (0.5, 0.45), (1.0, 1.2), golpe=True, flash=True)
clip("LT14", g_bank - 0.05, g_bank + 1.2, golpe=True, flash=True)
img("Raul_Bautista_02", g_bank + 1.2, g_big - 0.05, (0.5, 0.5), (1.2, 1.05), golpe=True)
clip("LT26", g_big - 0.05, g_big + 1.3, golpe=True, flash=True)
clip("LT30", g_big + 1.3, g_rank - 0.05, golpe=True)
img("Vice_City_08", g_rank - 0.05, g_rule - 0.05, (0.5, 0.5), (1.12, 1.0), golpe=True, flash=True)
clip("LT21", g_rule - 0.05, g_rule + 1.0, golpe=True, flash=True)
clip("LT17", g_rule + 1.0, ini_cap[0], golpe=True)
GANCHO_T = [
    {"tipo": "grande", "texto": "FISHING PAYS $0", "desde": 0.05, "hasta": g_par - 0.1},
    {"tipo": "grande", "texto": "A TALKING PARROT PAYS MORE", "color": "amarillo", "desde": g_par, "hasta": g_bank - 0.1},
    {"tipo": "grande", "texto": "BANK CASH? CAN'T SPEND IT", "color": "rosa", "desde": g_bank + 0.1, "hasta": g_big - 0.1},
    {"tipo": "grande", "texto": "LOCKED UNTIL CHAPTER 4", "desde": g_big + 0.1, "hasta": g_rank - 0.1},
    {"tipo": "titulo", "texto": "11 WAYS TO MAKE MONEY", "sub": "IN GTA 6 · RANKED FROM WORST TO BEST", "desde": g_rank + 0.05, "hasta": g_rule - 0.1},
    {"tipo": "grande", "texto": "+ THE RULE THAT MATTERS MOST", "color": "amarillo", "desde": g_rule + 0.3, "hasta": ini_cap[0] - 0.05},
]
SFX = [[e["desde"], "whoosh"] for e in escenas] + [[c["desde"], "golpe"] for c in GANCHO_T] + [[g_rank, "subida"]]

puestos = []
for i, (tit, parte, vis) in enumerate(PUESTOS):
    a = ini_p[i]
    b = ini_p[i + 1] if i + 1 < len(PUESTOS) else fin_rank
    if i + 1 < len(PUESTOS) and parte != PUESTOS[i + 1][1]:
        b = min(b, ini_cap[parte])
    if i == 0 or PUESTOS[i - 1][1] != parte:
        tramo(ini_cap[parte - 1], a, vis[-1:])       # tarjeta de parte sobre una imagen del primer puesto
    tramo(a, b, vis)
    puestos.append({"n": f"#{11 - i}", "titulo": f"#{11 - i} · {tit}", "desde": round(a, 3), "hasta": round(b, 3), "color": COLOR_PARTE[parte]})
tramo(fin_rank, ini_cap[4], ["Vice_City_27", "LT32", "Vice_City_08"])
fin_regla = buscar("So, eleven ways to make money") - 0.2
tramo(ini_cap[4], fin_regla, REGLA)
tramo(fin_regla, fin, FINAL)

T = lambda f, d=0: round(buscar(f, d), 3)
VEREDICTOS = [["PAY: $0", "RISK: NONE", "FUN: HIGH", "MONEY: SKIP IT"],
              ["PAY: HUGE ON PAPER", "REAL PAY: $0", "ONLY AFTER THE STORY, FOR FUN"],
              ["PAY: LOW", "RISK: MEDIUM", "ONLY IN YOUR FIRST HOURS"],
              ["PAY: SMALL · ONE TIME", "RISK: ALMOST NONE", "DO IT IN YOUR FIRST HOUR"],
              ["PAY: STEADY", "RISK: LOW (WATCH THE GATORS)", "A BREAK FROM THE COPS"],
              ["PAY: GOOD EARLY", "RISK: VERY LOW", "BEST SAFE MONEY"],
              ["PAY: SOLID · REPEATABLE", "RISK: MEDIUM", "BEST EVERYDAY MONEY"],
              ["PAY: BEST EARLY GAME", "RISK: HIGH", "FINISH THE SALE"],
              ["PAY: BIG", "RISK: HIGH", "YOUR ACCOUNT GETS SERIOUS"],
              ["PAY: BIG (ONCE YOU CAN SPEND IT)", "RISK: VERY HIGH", "CHAPTER 3+ ONLY"],
              ["PAY: HIGHEST IN THE GAME", "RISK: HIGHEST IN THE GAME"]]
tarjetas = list(GANCHO_T)
for i, v in enumerate(VEREDICTOS):
    a = T("My verdict?", ini_p[i])
    b = ini_p[i + 1] if i + 1 < len(PUESTOS) else fin_rank
    tarjetas.append({"tipo": "lista", "titulo": f"Verdict · #{11 - i} {PUESTOS[i][0].title()}", "lineas": v, "desde": a, "hasta": round(min(a + 7.5, b - 0.3), 3)})
def P_(texto, frase, fondo="amarillo", dur=5, d=0):
    a = T(frase, d)
    tarjetas.append({"tipo": "pastilla", "texto": texto, "fondo": fondo, "desde": a, "hasta": round(a + dur, 3)})
def L_(titulo, lineas, frase, hasta_frase=None, dur=7, d=0):
    a = T(frase, d)
    b = T(hasta_frase, a) if hasta_frase else a + dur
    tarjetas.append({"tipo": "lista", "titulo": titulo, "lineas": lineas, "desde": a, "hasta": round(b, 3)})
P_("CATCH AND RELEASE · YOU KEEP NOTHING", "Fishing in GTA 6 is catch", "rosa", 6, ini_p[0])
L_("The money cheat", ["UP · RIGHT · DOWN · LEFT", "UP · LEFT · DOWN · RIGHT", "= $250,000"], "Up, right, down, left", "So why is it near", d=ini_p[1])
L_("The catch", ["Unlocks only after the story", "Saving OFF for that session", "Trophies & achievements OFF", "Never reaches your real save"], "First, the code only", "So it's fun to mess", d=ini_p[1])
P_("A FEW HUNDRED DOLLARS · COPS ARRIVE FAST", "A normal store robbery pays", "rosa", 6, ini_p[2])
L_("The police only come if", ["Someone SEES the crime", "Someone REPORTS it", "An ALARM goes off"], "a crime has to be seen", "And if they do chase", d=ini_p[2])
P_("COPS REMEMBER YOUR CAR & OUTFIT", "the cops remember your car", "amarillo", 5, ini_p[2])
P_("THREE SHEETS LIQUOR · KEY LENTO", "Head to Three Sheets", "amarillo", 5, ini_p[3])
P_("OVER $1,300 · ONE TIME ONLY", "Guides report over thirteen", "rosa", 5, ini_p[3])
P_("170+ SPECIES IN LEONIDA", "Leonida has more than one", "amarillo", 5, ini_p[4])
L_("Treasure diving", ["Scuba gear", "Metal detector", "Zero combat · no police"], "Grab scuba gear", dur=8, d=ini_p[5])
L_("WAINK scan shows", ["The lock", "The alarm", "The tracker", "What the car is worth"], "open the WAINK app", "Then the tracker decides", d=ini_p[6])
L_("The tracker picks your buyer", ["NO TRACKER → Moses (chapter 2) · ~$1,000", "STANDARD → Pay 'n' Spray", "ADVANCED → one buyer in Vice City"], "Then the tracker decides", "Here's the part that", d=ini_p[6])
P_("REGISTER IT · THE FIRST ONE IS FREE", "In chapter two, Moses can", "amarillo", 6, ini_p[6])
L_("Two steps", ["1 · STEAL from stash houses", "2 · SELL it (early: Brian's warehouse)"], "So it's a two-step job", dur=7, d=ini_p[7])
P_("CHAPTER 3 · YASMANI'S JOBS", "These open up in chapter", "amarillo", 5, ini_p[8])
P_("$10,000 - $25,000 PER STORE", "Guides report somewhere between", "rosa", 6, ini_p[8])
L_("Bank cash", ["MARKED: you can't spend it", "A fence turns it into clean cash", "Fences need the DYE PACK JAMMER", "The jammer = chapter 3"], "That money is marked", "Get the jammer first", d=ini_p[9])
P_("END OF CHAPTER 4 · OPTIONAL MISSION", "The big vault robberies", "rosa", 6, ini_p[10])
L_("The ranking", ["D · Fishing · Money cheat · Stores", "C · Parrot · Hunting · Treasure diving", "B · Stolen cars · Illegal operations", "A · Jewelry stores · Banks", "S · THE BIG BANK VAULTS"], "So let's put the whole list", "Screenshot that, and")
P_("ATM FINDER IN THE BUCKME APP", "The app even has an", "amarillo", 5, ini_cap[4])
P_("ACCOUNT FULL → NEW MONEY WAITS AS PENDING", "When it's full, new money", "rosa", 6, ini_cap[4])
L_("Where your money lives", ["POCKET · lost if you die or get busted", "BANK (BuckMe) · safer, has a limit", "FAMILY SAVINGS · never comes out, never lost"], "So here's the real ranking", "So, eleven ways")
plan = {"voz": "voz.mp3", "palabras": "palabras.json", "salida": "VCDT_L02_Money_Ranked.mp4", "duracion": round(fin, 2), "bpm": 98, "musica": 0.09,
        "musica_gancho": 0.26, "gancho_hasta": round(ini_cap[0], 2), "sfx": SFX, "escenas": escenas, "secretos": puestos,
        "capitulos": [{"num": i + 1, "titulo": c, "desde": round(ini_cap[i], 3)} for i, c in enumerate(CAPITULOS)],
        "tarjetas": tarjetas}
(B / "plan.json").write_text(json.dumps(plan, indent=1, ensure_ascii=False))
print(f"{len(escenas)} escenas, {fin / 60:.1f} min; imágenes distintas {len(usados)}; clips {sum('video' in e for e in escenas)}")
cap = [(0, "Intro")] + [(ini_cap[i], f"Part {i + 1}: {c}") for i, c in enumerate(CAPITULOS[:4])]
cap += [(ini_p[i], f"#{11 - i} {PUESTOS[i][0].title()}") for i in range(11)] + [(fin_rank, "The full ranking"), (ini_cap[4], "The rule that matters most")]
txt = "\n".join(f"{int(x // 60)}:{int(x % 60):02d} {t}" for x, t in sorted(cap))
(B / "capitulos.txt").write_text(txt + "\n")
print(txt)
