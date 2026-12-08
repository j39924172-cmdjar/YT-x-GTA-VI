import json
LT="../../videos/oficiales/GTAVI_Launch_Trailer.mp4"; PL="../../videos/oficiales/GTAVI_Pre-Load_Now.mp4"
def v(f,ini,a,b): return {"video":f,"inicio":ini,"desde":a,"hasta":b,"foco":[0.5,0.5],"zoom":[1.0,1.08]}
def im(n,a,b,foco,ff=None,z=(1.05,1.18),et=None):
    d={"img":f"capturas/{n}.jpg","desde":a,"hasta":b,"foco":foco,"foco_fin":ff or [foco[0]+0.02,foco[1]+0.02],"zoom":list(z)}
    if et: d["etiqueta"]=et
    return d
def et(t,f,fl,desde=0.2): return {"texto":t,"fondo":f,"pos":[540,1600],"desde":desde,"flecha":fl}
E=[v(LT,7.02,0,2.5), v(LT,11.95,2.5,4.6),
 im("Jason_Duval_01",4.6,7.5,[0.5,0.42],z=(1.05,1.2),et=et("NO FIRST-PERSON MODE","amarillo",[0.5,0.38],0.3)),
 v(LT,26.42,7.5,8.8), v(PL,5.25,8.8,10.2), v(LT,40.48,10.2,12.0),
 im("Jason_Duval_04",12.0,15.0,[0.5,0.45],z=(1.05,1.22),et=et("THE PHONE","rosa",[0.55,0.45],0.3)),
 v(LT,2.72,15.0,17.4), v(LT,47.02,17.4,19.2), v(LT,39.05,19.2,20.5), v(LT,55.22,20.5,21.8),
 im("Vice_City_24",21.8,24.6,[0.5,0.5],z=(1.18,1.05)),
 v(LT,59.95,24.6,27.6), v(LT,35.12,27.6,28.9), v(LT,32.85,28.9,29.8),
 im("Vice_City_08",29.8,32.4,[0.5,0.5],z=(1.05,1.18)),
 v(LT,73.85,32.4,34.4), v(PL,9.08,34.4,35.3),
 im("Vice_City_24",35.3,38.0,[0.45,0.5],z=(1.05,1.25),et=et("TWO CARS","amarillo",[0.45,0.5],0.3)),
 v(LT,40.48,38.0,39.8),
 im("Jason_Duval_01",39.8,42.0,[0.5,0.45],z=(1.2,1.05)),
 v(LT,7.02,42.0,44.2), v(LT,68.58,44.2,47.0), v(LT,59.95,47.0,48.9)]
def g(t,a,b,c,giro=False): return {"tipo":"golpe","texto":t,"desde":a,"hasta":b,"color":c,"giro":giro}
C=[{"tipo":"titulo","desde":0,"hasta":2.4,"lineas":[["FIRST","amarillo"],["PERSON","blanco"],["IN GTA 6?","rosa"]],"pastilla":"JASON"},
 g("NO BUTTON",8.2,9.9,"amarillo"),
 {"tipo":"pastillas","desde":12.7,"hasta":16.6,"items":[{"texto":"OPEN THE PHONE","fondo":"amarillo","desde":12.7,"y":760},{"texto":"PUT IT AWAY","fondo":"rosa","color":"blanco","desde":13.5,"y":880}]},
 g("PATCHED",23.3,25.0,"rosa"),
 g("GONE",28.7,29.8,"amarillo"),
 g("24 HOURS LATER",32.4,34.3,"rosa",True),
 {"tipo":"pastillas","desde":34.4,"hasta":37.4,"items":[{"texto":"2 CARS","fondo":"amarillo","icono":"ok","desde":34.4,"y":760},{"texto":"1 GARAGE","fondo":"rosa","color":"blanco","icono":"ok","desde":35.9,"y":880}]},
 {"tipo":"cta","desde":46.3,"hasta":99,"lineas":["FOLLOW","FOR MORE GTA 6 SECRETS"]}]
P={"voz":"voz.mp3","palabras":"palabras.json","salida":"final.mp4","fuente":"Footage: Rockstar Games","marca":"VICECITY DAYS TV","musica":{"bpm":126,"volumen":0.3},
 "palabras_clave":["first","person?","Nothing.","trick","phone,","eyes.","crazier.","patch","Gone.","day","new","garage.","word.","still","Follow","secrets."],
 "escenas":E,"capas":C}
json.dump(P,open("plan.json","w"),indent=1,ensure_ascii=False)
