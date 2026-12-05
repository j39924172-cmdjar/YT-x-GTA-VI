import json
LT="../../videos/oficiales/GTAVI_Launch_Trailer.mp4"; PL="../../videos/oficiales/GTAVI_Pre-Load_Now.mp4"
def v(f,ini,a,b): return {"video":f,"inicio":ini,"desde":a,"hasta":b,"foco":[0.5,0.5],"zoom":[1.0,1.08]}
def im(n,a,b,foco,ff=None,z=(1.05,1.18),et=None):
    d={"img":f"capturas/{n}.jpg","desde":a,"hasta":b,"foco":foco,"foco_fin":ff or [foco[0]+0.02,foco[1]+0.02],"zoom":list(z)}
    if et: d["etiqueta"]=et
    return d
def et(t,f,fl,desde=0.2): return {"texto":t,"fondo":f,"pos":[540,1600],"desde":desde,"flecha":fl}
E=[v(LT,68.58,0,2.9), v(LT,14.25,2.9,3.8), v(LT,55.22,3.8,6.0),
 im("Leonida_Keys_01",6.0,8.2,[0.5,0.4],z=(1.05,1.2)),
 v(LT,2.72,8.2,10.6),
 im("Grassrivers_03",10.6,13.2,[0.5,0.35],z=(1.05,1.2),et=et("STORM THERE","rosa",[0.55,0.25],0.4)),
 v(LT,47.02,13.2,15.4), v(LT,26.42,15.4,17.8),
 im("Vice_City_27",17.8,20.4,[0.5,0.7],z=(1.2,1.05),et=et("PUDDLES STAY","amarillo",[0.5,0.75],0.4)),
 v(LT,32.85,20.4,21.9), v(PL,11.25,21.9,24.2), v(LT,10.02,24.2,26.0), v(LT,73.85,26.0,28.0),
 v(LT,47.5,28.0,29.8), v(LT,55.5,29.8,31.2), v(LT,39.05,31.2,34.2),
 im("Leonida_Keys_05",34.2,35.6,[0.5,0.5],z=(1.05,1.15)),
 v(LT,63.22,35.6,37.4), v(LT,7.02,37.4,39.6),
 v(LT,69.5,39.6,42.4), v(LT,14.4,42.4,44.8),
 im("Vice_City_08",44.8,47.9,[0.5,0.5],z=(1.18,1.05))]
def g(t,a,b,c,giro=False): return {"tipo":"golpe","texto":t,"desde":a,"hasta":b,"color":c,"giro":giro}
C=[{"tipo":"titulo","desde":0,"hasta":2.8,"lineas":[["WHAT IF JASON","amarillo"],["FLIES INTO A","blanco"],["HURRICANE?","rosa"]],"pastilla":"GTA 6"},
 g("HURRICANES",6.8,8.2,"amarillo"), g("IT FIGHTS YOU",22.0,23.8,"amarillo"), g("PLANE DAMAGE",32.6,34.3,"rosa",True),
 {"tipo":"pastillas","desde":13.2,"hasta":17.6,"items":[{"texto":"SUN HERE","fondo":"amarillo","icono":"ok","desde":14.2,"y":760},{"texto":"STORM THERE","fondo":"rosa","color":"blanco","desde":15.4,"y":880}]},
 {"tipo":"pastillas","desde":36.0,"hasta":39.5,"items":[{"texto":"WEATHER FIXED","fondo":"amarillo","icono":"ok","desde":38.2,"y":820}]},
 {"tipo":"cta","desde":44.8,"hasta":99,"lineas":["FOLLOW","FOR MORE GTA 6 SECRETS"]}]
P={"voz":"voz.mp3","palabras":"palabras.json","salida":"final.mp4","fuente":"Footage: Rockstar Games","marca":"VICECITY DAYS TV","musica":{"bpm":128,"volumen":0.3},
 "palabras_clave":["hurricane?","tropical","hurricanes.","local.","storm","puddles","fights","boat","waves","plane","damage","patch","fast.","Follow","secrets."],
 "escenas":E,"capas":C}
json.dump(P,open("plan.json","w"),indent=1,ensure_ascii=False)
