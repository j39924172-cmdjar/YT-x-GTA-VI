import json
LT="../../videos/oficiales/GTAVI_Launch_Trailer.mp4"; PL="../../videos/oficiales/GTAVI_Pre-Load_Now.mp4"
UE="ULTIMATE_EDITION_"
def v(f,ini,a,b): return {"video":f,"inicio":ini,"desde":a,"hasta":b,"foco":[0.5,0.5],"zoom":[1.0,1.08]}
def im(n,a,b,foco,ff=None,z=(1.05,1.18),et=None):
    d={"img":f"capturas/{n}.jpg","desde":a,"hasta":b,"foco":foco,"foco_fin":ff or [foco[0]+0.02,foco[1]+0.02],"zoom":list(z)}
    if et: d["etiqueta"]=et
    return d
def et(t,f,fl,desde=0.2): return {"texto":t,"fondo":f,"pos":[540,1600],"desde":desde,"flecha":fl}
E=[v(LT,47.02,0,1.3), v(LT,39.05,1.3,2.6),
 im(UE+"GROTTI_CHEETAH_02",2.6,4.0,[0.5,0.55],z=(1.1,1.25)),
 v(LT,26.42,4.0,5.3), v(LT,40.48,5.3,6.8),
 im("VINTAGE_VICE_CITY_PACK_VAPID_STANIER_01",6.8,9.2,[0.5,0.5],z=(1.1,1.25),et=et("OLD CAR","amarillo",[0.5,0.45],0.3)),
 v(LT,59.95,9.2,10.9), v(LT,68.58,10.9,12.4), v(LT,33.68,12.4,13.7), v(LT,63.22,13.7,14.4),
 im(UE+"RIDEOUT_CUSTOMS_01",14.4,16.8,[0.5,0.55],z=(1.2,1.08)),
 v(LT,55.22,16.8,18.4), v(LT,11.95,18.4,20.2),
 im(UE+"GROTTI_CHEETAH_01",20.2,22.6,[0.5,0.55],z=(1.1,1.25),et=et("WON'T START","rosa",[0.5,0.45],0.4)),
 im("Jason_Duval_04",22.6,25.0,[0.4,0.45],z=(1.1,1.25),et=et("KEY CLONER","amarillo",[0.4,0.25],0.5)),
 v(LT,35.12,25.0,26.3), v(LT,70.5,26.3,28.6),
 im("Jason_Duval_18",28.6,31.0,[0.6,0.45],z=(1.15,1.3),et=et("SCAN FIRST","amarillo",[0.6,0.3],0.4)),
 v(LT,27.88,31.0,32.4), v(LT,47.9,32.4,33.6),
 im(UE+"GROTTI_CHEETAH_02",33.6,36.0,[0.35,0.5],ff=[0.6,0.5],z=(1.2,1.3),et=et("ADVANCED TRACKER","rosa",[0.45,0.45],0.5)),
 v(LT,39.05,36.0,37.3), v(LT,61.2,37.3,39.2), v(PL,11.25,39.2,40.6), v(LT,67.12,40.6,41.9), v(LT,2.72,41.9,43.6),
 im("Vice_City_24",43.6,46.4,[0.5,0.5],z=(1.05,1.2)),
 im("Vice_City_08",46.4,49.8,[0.5,0.5],z=(1.18,1.05))]
def g(t,a,b,c,giro=False): return {"tipo":"golpe","texto":t,"desde":a,"hasta":b,"color":c,"giro":giro}
C=[{"tipo":"titulo","desde":0,"hasta":2.55,"lineas":[["WHAT IF JASON","amarillo"],["STEALS A CAR","blanco"],["WITH NO KEYS?","rosa"]],"pastilla":"GTA 6"},
 g("IMMOBILIZER",17.0,18.3,"amarillo"), g("KEY CLONER",23.0,24.3,"amarillo"), g("COPS KNOW",39.1,40.5,"rosa",True),
 {"tipo":"pastillas","desde":7.0,"hasta":14.3,"items":[{"texto":"OLD CAR: SLIM JIM","fondo":"amarillo","icono":"ok","desde":8.42,"y":760},{"texto":"SOMEONE INSIDE: PULL","fondo":"rosa","color":"blanco","desde":11.06,"y":880}]},
 {"tipo":"pastillas","desde":24.2,"hasta":31.5,"items":[{"texto":"CHAPTER 3","fondo":"rosa","color":"blanco","desde":24.8,"y":760},{"texto":"ON YOUR PHONE","fondo":"amarillo","icono":"ok","desde":27.6,"y":880}]},
 {"tipo":"cta","desde":46.7,"hasta":99,"lineas":["FOLLOW","FOR MORE GTA 6 SECRETS"]}]
P={"voz":"voz.mp3","palabras":"palabras.json","salida":"final.mp4","fuente":"Footage: Rockstar Games","marca":"VICECITY DAYS TV","musica":{"bpm":130,"volumen":0.3},
 "palabras_clave":["Jason","keys?","Easy.","slim","jim","out.","immobilizers.","start.","Key","Cloner.","phone.","WAINK","supercars","tracker.","cops","Follow","secrets."],
 "escenas":E,"capas":C}
json.dump(P,open("plan.json","w"),indent=1,ensure_ascii=False)
