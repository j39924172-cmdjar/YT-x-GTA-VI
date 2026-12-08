import json
LT="../../videos/oficiales/GTAVI_Launch_Trailer.mp4"; PL="../../videos/oficiales/GTAVI_Pre-Load_Now.mp4"
def v(f,ini,a,b): return {"video":f,"inicio":ini,"desde":a,"hasta":b,"foco":[0.5,0.5],"zoom":[1.0,1.08]}
def im(n,a,b,foco,ff=None,z=(1.05,1.18),et=None):
    d={"img":f"capturas/{n}.jpg","desde":a,"hasta":b,"foco":foco,"foco_fin":ff or [foco[0]+0.02,foco[1]+0.02],"zoom":list(z)}
    if et: d["etiqueta"]=et
    return d
def et(t,f,fl,desde=0.2): return {"texto":t,"fondo":f,"pos":[540,1600],"desde":desde,"flecha":fl}
E=[v(LT,59.95,0,2.6),
 im("Ambrosia_02",2.6,4.4,[0.5,0.5],z=(1.05,1.18)),
 im("Ambrosia_04",4.4,7.4,[0.5,0.5],z=(1.18,1.05)),
 v(LT,39.05,7.4,8.7), v(LT,40.48,8.7,10.4),
 im("Mount_Kalaga_National_Park_02",10.4,12.4,[0.5,0.5],z=(1.05,1.18)),
 v(LT,26.42,12.4,13.8), v(PL,9.08,13.8,14.8),
 im("Ambrosia_02",14.8,16.6,[0.45,0.55],z=(1.2,1.35),et=et("OPEN IT","rosa",[0.45,0.55],0.2)),
 v(LT,68.58,16.6,19.8),
 im("VINTAGE_VICE_CITY_PACK_VAPID_STANIER_01",19.8,22.8,[0.5,0.5],z=(1.05,1.22),et=et("LOOK CLOSER","amarillo",[0.5,0.45],0.4)),
 im("Grassrivers_08",22.8,24.4,[0.5,0.5],z=(1.1,1.3)),
 v(LT,2.72,24.4,26.4), v(LT,7.02,26.4,28.6), v(LT,35.12,28.6,29.9), v(LT,55.22,29.9,31.2),
 v(PL,5.25,31.2,32.6), v(LT,73.85,32.6,35.0), v(LT,47.02,35.0,36.8),
 im("Grassrivers_08",36.8,39.6,[0.5,0.5],z=(1.3,1.6)),
 im("VINTAGE_VICE_CITY_PACK_VAPID_STANIER_01",39.6,42.6,[0.5,0.55],z=(1.2,1.6)),
 v(LT,59.95,42.6,45.6), v(LT,68.58,45.6,48.0), v(LT,63.22,48.0,49.3)]
def g(t,a,b,c,giro=False): return {"tipo":"golpe","texto":t,"desde":a,"hasta":b,"color":c,"giro":giro}
C=[{"tipo":"titulo","desde":0,"hasta":2.5,"lineas":[["POSSESSED","rosa"],["CAR","blanco"],["IN GTA 6?","amarillo"]],"pastilla":"SECRET"},
 g("HIDDEN ON A FARM",3.0,4.4,"amarillo"),
 {"tipo":"pastillas","desde":7.2,"hasta":11.4,"items":[{"texto":"OLD FARMHOUSE","fondo":"amarillo","desde":7.2,"y":760},{"texto":"TINY GARAGE","fondo":"rosa","color":"blanco","desde":10.1,"y":880}]},
 g("OPEN THE DOOR",15.1,16.6,"rosa"),
 g("RED HEADLIGHTS",21.5,23.2,"rosa"),
 {"tipo":"pastillas","desde":26.8,"hasta":31.3,"items":[{"texto":"CHRISTINE","fondo":"rosa","color":"blanco","desde":26.9,"y":760},{"texto":"STEPHEN KING","fondo":"amarillo","desde":28.8,"y":880}]},
 {"tipo":"pastillas","desde":34.3,"hasta":37.2,"items":[{"texto":"PHANTOM CAR","fondo":"amarillo","icono":"ok","desde":34.4,"y":820}]},
 g("P05 ESD",40.6,41.8,"amarillo"),
 g("POSSESSED",41.8,43.2,"rosa",True),
 {"tipo":"cta","desde":46.4,"hasta":99,"lineas":["FOLLOW","FOR MORE GTA 6 SECRETS"]}]
P={"voz":"voz.mp3","palabras":"palabras.json","salida":"final.mp4","fuente":"Footage: Rockstar Games","marca":"VICECITY DAYS TV","musica":{"bpm":120,"volumen":0.3},
 "palabras_clave":["possessed","farm.","garage.","Open","red","red.","crazier.","Christine,","Stephen","King's","phantom","plate.","Possessed.","Follow","secrets."],
 "escenas":E,"capas":C}
json.dump(P,open("plan.json","w"),indent=1,ensure_ascii=False)
