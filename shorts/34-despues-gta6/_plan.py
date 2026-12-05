import json
LT="../../videos/oficiales/GTAVI_Launch_Trailer.mp4"; PL="../../videos/oficiales/GTAVI_Pre-Load_Now.mp4"
def v(f,ini,a,b): return {"video":f,"inicio":ini,"desde":a,"hasta":b,"foco":[0.5,0.5],"zoom":[1.0,1.08]}
def im(n,a,b,foco,ff=None,z=(1.05,1.18),et=None):
    d={"img":f"capturas/{n}.jpg","desde":a,"hasta":b,"foco":foco,"foco_fin":ff or [foco[0]+0.02,foco[1]+0.02],"zoom":list(z)}
    if et: d["etiqueta"]=et
    return d
def et(t,f,fl,desde=0.2): return {"texto":t,"fondo":f,"pos":[540,1600],"desde":desde,"flecha":fl}
E=[v(LT,68.58,0,2.9), v(LT,26.42,2.9,5.0), v(LT,47.02,5.0,7.0),
 im("Vice_City_08",7.0,9.0,[0.5,0.5],z=(1.05,1.18)),
 v(LT,67.12,9.0,11.0), v(LT,32.85,11.0,12.2),
 im("Vice_City_24",12.2,14.5,[0.5,0.5],z=(1.2,1.05)),
 v(LT,7.02,14.5,15.8), v(LT,11.95,15.8,17.5),
 im("Jason_Duval_01",17.5,20.0,[0.5,0.4],z=(1.05,1.2),et=et("BUILT FOR GTA 6","amarillo",[0.5,0.35],0.3)),
 v(LT,39.05,20.0,21.4), v(LT,10.02,21.4,23.8), v(LT,59.95,23.8,26.6),
 im("Vice_City_24",26.6,28.8,[0.4,0.55],z=(1.05,1.2)),
 v(LT,55.22,28.8,31.2),
 im("Vice_City_02",31.2,33.6,[0.5,0.5],z=(1.05,1.2),et=et("VICE CITY","rosa",[0.5,0.45],0.3)),
 v(LT,2.72,33.6,35.2), v(LT,40.48,35.2,36.4), v(LT,69.6,36.4,38.5), v(PL,5.25,38.5,40.2),
 im("Vice_City_03",40.2,42.6,[0.5,0.5],z=(1.18,1.05))]
def g(t,a,b,c,giro=False): return {"tipo":"golpe","texto":t,"desde":a,"hasta":b,"color":c,"giro":giro}
C=[{"tipo":"titulo","desde":0,"hasta":2.8,"lineas":[["WHAT HAPPENS","amarillo"],["AFTER","blanco"],["GTA 6?","rosa"]],"pastilla":"ROCKSTAR"},
 g("13 YEARS",6.0,7.4,"amarillo"), g("NOT STARTING OVER",25.2,26.8,"amarillo"), g("1 YEAR LATER",31.7,33.4,"rosa",True),
 {"tipo":"pastillas","desde":15.7,"hasta":17.8,"items":[{"texto":"ENGINE","fondo":"amarillo","icono":"ok","desde":15.9,"y":700},{"texto":"TOOLS","fondo":"amarillo","icono":"ok","desde":16.4,"y":820},{"texto":"TEAM","fondo":"rosa","color":"blanco","icono":"ok","desde":16.9,"y":940}]},
 {"tipo":"pastillas","desde":35.3,"hasta":36.4,"items":[{"texto":"NOT 8 YEARS","fondo":"rosa","color":"blanco","desde":35.4,"y":820}]},
 {"tipo":"cta","desde":40.2,"hasta":99,"lineas":["FOLLOW","FOR MORE GTA 6 SECRETS"]}]
P={"voz":"voz.mp3","palabras":"palabras.json","salida":"final.mp4","fuente":"Footage: Rockstar Games","marca":"VICECITY DAYS TV","musica":{"bpm":126,"volumen":0.3},
 "palabras_clave":["already","eight-year","thirteen","decade","Bloomberg.","engine,","tools","team","quickly.","foundations","apart.","2001.","Vice","year","eight.","Follow","secrets."],
 "escenas":E,"capas":C}
json.dump(P,open("plan.json","w"),indent=1,ensure_ascii=False)
