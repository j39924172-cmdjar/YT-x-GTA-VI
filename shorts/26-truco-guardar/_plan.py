import json
LT="../../videos/oficiales/GTAVI_Launch_Trailer.mp4"; PL="../../videos/oficiales/GTAVI_Pre-Load_Now.mp4"
def v(f,ini,a,b): return {"video":f,"inicio":ini,"desde":a,"hasta":b,"foco":[0.5,0.5],"zoom":[1.0,1.08]}
def im(n,a,b,foco,ff=None,z=(1.05,1.18),et=None):
    d={"img":f"capturas/{n}.jpg","desde":a,"hasta":b,"foco":foco,"foco_fin":ff or [foco[0]+0.02,foco[1]+0.02],"zoom":list(z)}
    if et: d["etiqueta"]=et
    return d
def et(t,f,fl,desde=0.2): return {"texto":t,"fondo":f,"pos":[540,1600],"desde":desde,"flecha":fl}
E=[v(LT,59.95,0,1.3), v(LT,47.02,1.3,2.0),
 im("Jason_Duval_04",2.0,3.4,[0.4,0.45],z=(1.1,1.25),et=et("CHEAT","rosa",[0.4,0.25],0.3)),
 v(LT,68.58,3.4,4.7),
 im("Jason_Duval_02",4.7,7.2,[0.5,0.45],z=(1.1,1.25)),
 v(LT,26.42,7.2,8.4), v(LT,39.05,8.4,9.7), v(LT,32.85,9.7,10.4),
 im("Vice_City_27",10.4,12.9,[0.5,0.5],z=(1.05,1.2),et=et("WIPED","amarillo",[0.5,0.4],0.6)),
 v(LT,35.12,12.9,14.2), v(LT,11.95,14.2,15.6),
 im("Jason_Duval_18",15.6,17.9,[0.6,0.45],z=(1.15,1.3)),
 v(LT,47.02,17.9,19.2),
 im("Raul_Bautista_02",19.2,21.6,[0.22,0.86],z=(1.15,1.3),et=et("YOUR LOOT","amarillo",[0.2,0.88],0.4)),
 v(LT,61.5,21.6,23.0), v(LT,33.68,23.0,24.3),
 im("Jason_Duval_04",24.3,26.6,[0.4,0.4],z=(1.25,1.35),et=et("CHEAT CODE","rosa",[0.4,0.25],0.3)),
 v(LT,70.5,26.6,28.4), v(LT,63.22,28.4,29.15), v(LT,40.48,29.15,31.0), v(LT,55.22,31.0,32.6),
 v(LT,67.12,32.6,33.95), v(PL,11.25,33.95,35.3),
 im("Boobie_Ike_01",35.3,37.6,[0.6,0.5],z=(1.1,1.25)),
 v(LT,2.72,37.6,39.3), v(LT,26.42,39.3,40.6), v(LT,39.05,40.6,41.9),
 im("Vice_City_24",41.9,44.5,[0.5,0.5],z=(1.05,1.2)),
 im("Vice_City_08",44.5,48.2,[0.5,0.5],z=(1.18,1.05))]
def g(t,a,b,c,giro=False): return {"tipo":"golpe","texto":t,"desde":a,"hasta":b,"color":c,"giro":giro}
C=[{"tipo":"titulo","desde":0,"hasta":1.95,"lineas":[["WHAT IF JASON","amarillo"],["USES A","blanco"],["CHEAT?","rosa"]],"pastilla":"GTA 6"},
 g("15 SLOTS",6.26,7.4,"amarillo"), g("GONE",21.1,22.2,"rosa"), g("NO SAVES",26.1,27.6,"rosa",True),
 {"tipo":"pastillas","desde":7.5,"hasta":10.3,"items":[{"texto":"15 MANUAL","fondo":"amarillo","icono":"ok","desde":7.6,"y":760},{"texto":"1 AUTOSAVE","fondo":"rosa","color":"blanco","desde":8.74,"y":880}]},
 {"tipo":"pastillas","desde":34.1,"hasta":38.9,"items":[{"texto":"1 · SAVE","fondo":"amarillo","icono":"ok","desde":34.24,"y":700},{"texto":"2 · CHEAT","fondo":"rosa","color":"blanco","desde":35.48,"y":820},{"texto":"3 · RELOAD","fondo":"amarillo","icono":"ok","desde":36.84,"y":940}]},
 {"tipo":"cta","desde":44.7,"hasta":99,"lineas":["FOLLOW","FOR MORE GTA 6 SECRETS"]}]
P={"voz":"voz.mp3","palabras":"palabras.json","salida":"final.mp4","fuente":"Footage: Rockstar Games","marca":"VICECITY DAYS TV","musica":{"bpm":130,"volumen":0.3},
 "palabras_clave":["Jason","cheat?","hours.","trap.","fifteen","one","wipes","thing.","Gone.","worse.","cheat,","off","stick.","Save","reload","Follow","secrets."],
 "escenas":E,"capas":C}
json.dump(P,open("plan.json","w"),indent=1,ensure_ascii=False)
