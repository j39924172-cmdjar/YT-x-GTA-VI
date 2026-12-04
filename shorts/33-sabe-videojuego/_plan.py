import json
LT="../../videos/oficiales/GTAVI_Launch_Trailer.mp4"; PL="../../videos/oficiales/GTAVI_Pre-Load_Now.mp4"
K=44.9/51.2
def v(f,ini,a,b):
    a,b=round(a*K,2),round(b*K,2)
    return {"video":f,"inicio":ini,"desde":a,"hasta":b,"foco":[0.5,0.5],"zoom":[1.0,1.08]}
def im(n,a,b,foco,ff=None,z=(1.05,1.18),et=None):
    a,b=round(a*K,2),round(b*K,2)
    d={"img":f"capturas/{n}.jpg","desde":a,"hasta":b,"foco":foco,"foco_fin":ff or [foco[0]+0.02,foco[1]+0.02],"zoom":list(z)}
    if et: d["etiqueta"]=et
    return d
def et(t,f,fl,desde=0.2): return {"texto":t,"fondo":f,"pos":[540,1600],"desde":desde,"flecha":fl}
E=[v(LT,58.55,0,1.3), v(LT,67.12,1.3,2.0), v(LT,58.9,2.0,3.6),
 v(LT,55.22,3.6,5.3), v(PL,10.15,5.3,7.0),
 im("Vice_City_02",7.0,9.8,[0.5,0.5],z=(1.05,1.2)),
 v(LT,73.85,9.8,12.0), v(LT,47.02,12.0,13.4),
 im("Vice_City_02",13.4,16.6,[0.55,0.55],z=(1.25,1.08),et=et("SAN ANDREAS REMASTER","amarillo",[0.55,0.45],0.3)),
 v(LT,68.58,16.6,18.2), v(LT,39.05,18.2,19.8), v(LT,26.42,19.8,21.1),
 v(LT,14.25,21.1,22.0), v(LT,2.72,22.0,24.2),
 im("Vice_City_03",24.2,27.0,[0.5,0.55],z=(1.08,1.2),et=et("BELVILLE","amarillo",[0.5,0.6],0.2)),
 v(PL,11.25,27.0,28.4), v(LT,40.48,28.4,30.3),
 v(LT,57.12,30.3,31.6),
 im("Vice_City_03",31.6,34.3,[0.4,0.6],z=(1.25,1.1)),
 v(PL,9.08,34.3,35.3), v(LT,58.55,35.3,36.6),
 im("Vice_City_24",36.6,38.6,[0.45,0.5],z=(1.2,1.06)),
 v(LT,68.9,38.6,41.1),
 im("Vice_City_08",41.1,42.8,[0.5,0.5],z=(1.05,1.15)),
 v(LT,26.42,42.8,44.4),
 im("Vice_City_24",44.4,46.2,[0.5,0.5],z=(1.05,1.15)),
 v(PL,5.25,46.2,47.5),
 im("Vice_City_08",47.5,51.3,[0.5,0.5],z=(1.18,1.05))]
def g(t,a,b,c,giro=False):
    a,b=round(a*K,2),round(b*K,2)
    return {"tipo":"golpe","texto":t,"desde":a,"hasta":b,"color":c,"giro":giro}
C=[{"tipo":"titulo","desde":0,"hasta":2.6,"lineas":[["HE KNOWS","amarillo"],["IT'S A","blanco"],["VIDEO GAME","rosa"]],"pastilla":"GTA 6"},
 g("2021",7.1,8.6,"amarillo"), g("SAME HOUSE",24.1,25.6,"amarillo"), g("IT'S A VIDEO GAME",39.3,41.0,"rosa",True),
 {"tipo":"pastillas","desde":27.0,"hasta":30.4,"items":[{"texto":"SAME GARAGE","fondo":"amarillo","icono":"ok","desde":27.1,"y":700},{"texto":"SAME PALM TREES","fondo":"amarillo","icono":"ok","desde":28.4,"y":820},{"texto":"SAME BUSHES","fondo":"rosa","color":"blanco","icono":"ok","desde":29.7,"y":940}]},
 {"tipo":"pastillas","desde":34.3,"hasta":36.4,"items":[{"texto":"NOTES EVERYWHERE","fondo":"rosa","color":"blanco","desde":34.4,"y":820}]},
 {"tipo":"cta","desde":48.0,"hasta":99,"lineas":["FOLLOW","FOR MORE GTA 6 SECRETS"]}]
for c in C:
    if c["tipo"]=="golpe": continue
    c["desde"]=round(c["desde"]*K,2); c["hasta"]=round(c["hasta"]*K,2) if c["hasta"]<90 else 99
    for it in c.get("items",[]): it["desde"]=round(it["desde"]*K,2)
P={"voz":"voz.mp3","palabras":"palabras.json","salida":"final.mp4","fuente":"Footage: Rockstar Games","marca":"VICECITY DAYS TV","musica":{"bpm":128,"volumen":0.3},
 "palabras_clave":["knows","2021,","UFO","saucer","Leonida.","Belville.","garage.","crazier.","everywhere.","video","game.","right.","never","Follow","secrets."],
 "escenas":E,"capas":C}
json.dump(P,open("plan.json","w"),indent=1,ensure_ascii=False)
