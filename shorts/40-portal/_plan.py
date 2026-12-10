import json
LT="../../videos/oficiales/GTAVI_Launch_Trailer.mp4"; PL="../../videos/oficiales/GTAVI_Pre-Load_Now.mp4"
def v(f,ini,a,b): return {"video":f,"inicio":ini,"desde":a,"hasta":b,"foco":[0.5,0.5],"zoom":[1.0,1.08]}
def im(n,a,b,foco,ff=None,z=(1.05,1.18),et=None):
    d={"img":f"capturas/{n}.jpg","desde":a,"hasta":b,"foco":foco,"foco_fin":ff or [foco[0]+0.02,foco[1]+0.02],"zoom":list(z)}
    if et: d["etiqueta"]=et
    return d
def et(t,f,fl,desde=0.2): return {"texto":t,"fondo":f,"pos":[540,1600],"desde":desde,"flecha":fl}
E=[v(LT,59.95,0,1.8), v(LT,7.02,1.8,4.1), v(LT,26.42,4.1,6.0),
 im("Grassrivers_08",6.0,9.5,[0.5,0.5],z=(1.05,1.2),et=et("SOMEWHERE IN LEONIDA","amarillo",[0.5,0.45],0.3)),
 v(LT,39.05,9.5,11.4), v(LT,40.48,11.4,13.3),
 im("Jason_Duval_04",13.3,16.4,[0.5,0.45],z=(1.05,1.2),et=et("UNKNOWN NUMBER","rosa",[0.55,0.5],1.2)),
 v(LT,11.95,16.4,18.5), v(PL,5.25,18.5,20.0),
 im("Vice_City_08",20.0,23.2,[0.5,0.5],z=(1.18,1.05)),
 v(LT,68.58,23.2,25.0), v(LT,2.72,25.0,27.0), v(LT,55.22,27.0,28.8), v(LT,63.22,28.8,30.6),
 v(LT,35.12,30.6,32.4), v(LT,73.85,32.4,34.2), v(LT,32.85,34.2,36.2), v(PL,9.08,36.2,38.6),
 v(LT,47.02,38.6,41.0), v(LT,7.02,41.0,43.8), v(LT,59.95,43.8,46.0), v(LT,26.42,46.0,48.2), v(LT,39.05,48.2,51.2)]
def g(t,a,b,c,giro=False): return {"tipo":"golpe","texto":t,"desde":a,"hasta":b,"color":c,"giro":giro}
C=[{"tipo":"titulo","desde":0,"hasta":2.3,"lineas":[["PORTAL","amarillo"],["TO 2002?","blanco"],["IN GTA 6","rosa"]],"pastilla":"SECRET"},
 g("12 SUBSTATIONS",7.4,8.9,"amarillo"),
 g("ONLY AT NIGHT",21.3,22.6,"rosa"),
 {"tipo":"pastillas","desde":22.7,"hasta":24.9,"items":[{"texto":"REACTOR 2","fondo":"amarillo","desde":22.7,"y":760}]},
 g("PURPLE PORTAL",25.3,26.9,"rosa"),
 g("BACK TO 2002",33.9,35.4,"amarillo",True),
 {"tipo":"pastillas","desde":35.4,"hasta":38.6,"items":[{"texto":"PS2 GRAPHICS","fondo":"amarillo","desde":34.6,"y":760},{"texto":"MALIBU CLUB","fondo":"rosa","color":"blanco","desde":36.6,"y":880}]},
 {"tipo":"pastillas","desde":41.2,"hasta":44.0,"items":[{"texto":"TOMMY'S SHIRT","fondo":"rosa","color":"blanco","desde":41.2,"y":760}]},
 {"tipo":"cta","desde":48.1,"hasta":99,"lineas":["FOLLOW","FOR MORE GTA 6 SECRETS"]}]
P={"voz":"voz.mp3","palabras":"palabras.json","salida":"final.mp4","fuente":"Footage: Rockstar Games","marca":"VICECITY DAYS TV","musica":{"bpm":128,"volumen":0.3},
 "palabras_clave":["portal","2002.","twelve","substations.","phone","unknown","crazier.","night.","Reactor","purple","Wait","Malibu","PS2","Kent","Tommy","Hawaiian","Follow","secrets."],
 "escenas":E,"capas":C}
json.dump(P,open("plan.json","w"),indent=1,ensure_ascii=False)
