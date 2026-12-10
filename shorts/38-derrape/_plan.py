import json
LT="../../videos/oficiales/GTAVI_Launch_Trailer.mp4"; PL="../../videos/oficiales/GTAVI_Pre-Load_Now.mp4"
def v(f,ini,a,b): return {"video":f,"inicio":ini,"desde":a,"hasta":b,"foco":[0.5,0.5],"zoom":[1.0,1.08]}
def im(n,a,b,foco,ff=None,z=(1.05,1.18),et=None):
    d={"img":f"capturas/{n}.jpg","desde":a,"hasta":b,"foco":foco,"foco_fin":ff or [foco[0]+0.02,foco[1]+0.02],"zoom":list(z)}
    if et: d["etiqueta"]=et
    return d
def et(t,f,fl,desde=0.2): return {"texto":t,"fondo":f,"pos":[540,1600],"desde":desde,"flecha":fl}
E=[v(LT,47.02,0,1.8), v(LT,7.02,1.8,4.1), v(LT,26.42,4.1,5.4), v(LT,39.05,5.4,6.9), v(LT,11.95,6.9,9.0),
 im("ULTIMATE_EDITION_WYMAN_CAR_COLLECTION_02",9.0,12.4,[0.5,0.55],z=(1.05,1.2),et=et("REAR WHEELS","amarillo",[0.62,0.62],0.4)),
 v(LT,40.48,12.4,14.2), v(LT,59.95,14.2,16.9), v(LT,2.72,16.9,19.4), v(LT,55.22,19.4,21.5),
 v(LT,47.02,21.5,23.0), v(LT,63.22,23.0,25.4), v(PL,5.25,25.4,26.9), v(LT,7.02,26.9,29.6),
 im("VINTAGE_VICE_CITY_PACK_VAPID_STANIER_01",29.6,33.2,[0.5,0.5],z=(1.05,1.2),et=et("LIGHT + POWERFUL","rosa",[0.5,0.55],0.4)),
 v(LT,35.12,33.2,35.3), v(LT,68.58,35.3,37.9),
 im("Vice_City_24",37.9,41.4,[0.5,0.5],z=(1.18,1.05)),
 v(PL,9.08,41.4,43.0), v(LT,11.95,43.0,44.8), v(LT,32.85,44.8,46.3), v(LT,73.85,46.3,48.9)]
def g(t,a,b,c,giro=False): return {"tipo":"golpe","texto":t,"desde":a,"hasta":b,"color":c,"giro":giro}
C=[{"tipo":"titulo","desde":0,"hasta":2.3,"lineas":[["DRIFTING","amarillo"],["WRONG?","blanco"],["IN GTA 6","rosa"]],"pastilla":"CAR TRICKS #7"},
 g("SPEED FIRST",9.3,10.8,"amarillo"),
 {"tipo":"pastillas","desde":12.5,"hasta":15.0,"items":[{"texto":"X · PLAYSTATION","fondo":"amarillo","desde":12.6,"y":760},{"texto":"A · XBOX","fondo":"rosa","color":"blanco","desde":13.5,"y":880}]},
 g("STEER THE OTHER WAY",20.6,22.0,"rosa"),
 {"tipo":"pastillas","desde":22.6,"hasta":27.0,"items":[{"texto":"TURN MORE","fondo":"amarillo","desde":23.2,"y":760},{"texto":"COUNTERSTEER MORE","fondo":"rosa","color":"blanco","desde":25.7,"y":880}]},
 g("REAR-WHEEL DRIVE",31.4,32.9,"amarillo"),
 g("NO DRIFT SCORE",38.4,40.0,"rosa",True),
 {"tipo":"pastillas","desde":40.0,"hasta":42.7,"items":[{"texto":"NO POINTS","fondo":"amarillo","icono":"no","desde":40.0,"y":760},{"texto":"NO RACES","fondo":"rosa","color":"blanco","icono":"no","desde":40.8,"y":880}]},
 {"tipo":"cta","desde":46.2,"hasta":99,"lineas":["FOLLOW","FOR MORE GTA 6 SECRETS"]}]
P={"voz":"voz.mp3","palabras":"palabras.json","salida":"final.mp4","fuente":"Footage: Rockstar Games","marca":"VICECITY DAYS TV","musica":{"bpm":128,"volumen":0.3},
 "palabras_clave":["wrong","fault.","handbrake.","speed","drift.","thing.","other","Countersteer","better.","rear-wheel","Wait","score","style.","Follow","secrets."],
 "escenas":E,"capas":C}
json.dump(P,open("plan.json","w"),indent=1,ensure_ascii=False)
