import json
LT="../../videos/oficiales/GTAVI_Launch_Trailer.mp4"; PL="../../videos/oficiales/GTAVI_Pre-Load_Now.mp4"
def v(f,ini,a,b): return {"video":f,"inicio":ini,"desde":a,"hasta":b,"foco":[0.5,0.5],"zoom":[1.0,1.08]}
def im(n,a,b,foco,ff=None,z=(1.05,1.18),et=None):
    d={"img":f"capturas/{n}.jpg","desde":a,"hasta":b,"foco":foco,"foco_fin":ff or [foco[0]+0.02,foco[1]+0.02],"zoom":list(z)}
    if et: d["etiqueta"]=et
    return d
def et(t,f,fl,desde=0.2): return {"texto":t,"fondo":f,"pos":[540,1600],"desde":desde,"flecha":fl}
E=[v(LT,11.95,0.00,1.93), v(LT,7.02,1.93,4.04),
 im("Jason_Duval_01",4.04,6.50,[0.5,0.42],z=(1.05,1.2),et=et("BROKE?","amarillo",[0.5,0.38],0.3)),
 v(LT,26.42,6.50,7.65), v(PL,5.25,7.65,8.88), v(LT,40.48,8.88,10.46),
 im("Vice_City_08",10.46,12.66,[0.5,0.5],z=(1.18,1.05)),
 v(LT,35.12,12.66,13.80),
 im("Raul_Bautista_02",13.80,16.17,[0.5,0.45],z=(1.05,1.18)),
 v(LT,55.22,16.17,17.32), v(LT,63.22,17.32,18.02), v(LT,32.85,18.02,18.63),
 v(LT,39.05,18.63,19.78), v(LT,59.95,19.78,22.50),
 im("Boobie_Ike_01",22.50,25.14,[0.5,0.45],z=(1.05,1.2),et=et("THE HUSTLE","rosa",[0.5,0.4],0.3)),
 v(LT,47.02,25.14,26.72), v(LT,35.12,26.72,27.86),
 im("Vice_City_24",27.86,29.88,[0.5,0.5],z=(1.05,1.18),et=et("THE OPEN WORLD","amarillo",[0.5,0.45],0.2)),
 v(LT,2.72,29.88,32.08), v(PL,9.08,32.08,32.96),
 im("Vice_City_24",32.96,34.81,[0.45,0.5],z=(1.2,1.05)),
 v(LT,11.95,34.81,36.74), v(LT,73.85,36.74,38.94), v(LT,68.58,38.94,41.84)]
def g(t,a,b,c,giro=False): return {"tipo":"golpe","texto":t,"desde":a,"hasta":b,"color":c,"giro":giro}
C=[{"tipo":"titulo","desde":0.00,"hasta":2.55,"lineas":[["TOO","blanco"],["BROKE","amarillo"],["IN GTA 6?","rosa"]],"pastilla":"JASON"},
 g("STORY STOPS?",2.99,4.48,"rosa"),
 {"tipo":"pastillas","desde":6.86,"hasta":9.14,"items":[{"texto":"FINISH A JOB","fondo":"amarillo","desde":6.86,"y":760},{"texto":"GET PAID","fondo":"amarillo","desde":7.91,"y":880},{"texto":"MOVE ON","fondo":"rosa","color":"blanco","desde":8.53,"y":1000}]},
 g("NEW RULES",10.90,12.57,"amarillo"),
 g("MONEY MATTERS MORE",16.44,18.11,"rosa"),
 g("PAY TO PROGRESS",22.59,24.26,"amarillo"),
 {"tipo":"pastillas","desde":26.81,"hasta":29.09,"items":[{"texto":"ROBBERIES","fondo":"amarillo","icono":"ok","desde":26.90,"y":760},{"texto":"HUSTLES","fondo":"amarillo","icono":"ok","desde":27.60,"y":880},{"texto":"OPEN WORLD","fondo":"rosa","color":"blanco","icono":"ok","desde":28.39,"y":1000}]},
 g("MISSIONS AREN'T ENOUGH",31.03,33.93,"rosa",True),
 {"tipo":"cta","desde":39.20,"hasta":99,"lineas":["FOLLOW","FOR MORE GTA 6 SECRETS"]}]
P={"voz":"voz.mp3","palabras":"palabras.json","salida":"final.mp4","fuente":"Footage: Rockstar Games","marca":"VICECITY DAYS TV","musica":{"bpm":126,"volumen":0.3},
 "palabras_clave":["broke","stop.","pay","paid,","rules","money","more","crazier.","cash","Robberies.","Hustles.","world.","won't","enough","waits","Follow","secrets."],
 "escenas":E,"capas":C}
json.dump(P,open("plan.json","w"),indent=1,ensure_ascii=False)
