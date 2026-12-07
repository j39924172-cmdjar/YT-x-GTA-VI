import json
LT="../../videos/oficiales/GTAVI_Launch_Trailer.mp4"; PL="../../videos/oficiales/GTAVI_Pre-Load_Now.mp4"
def v(f,ini,a,b): return {"video":f,"inicio":ini,"desde":a,"hasta":b,"foco":[0.5,0.5],"zoom":[1.0,1.08]}
def im(n,a,b,foco,ff=None,z=(1.05,1.18),et=None):
    d={"img":f"capturas/{n}.jpg","desde":a,"hasta":b,"foco":foco,"foco_fin":ff or [foco[0]+0.02,foco[1]+0.02],"zoom":list(z)}
    if et: d["etiqueta"]=et
    return d
def et(t,f,fl,desde=0.2): return {"texto":t,"fondo":f,"pos":[540,1600],"desde":desde,"flecha":fl}
E=[v(LT,68.58,0,2.6), v(LT,47.02,2.6,4.4),
 im("Vice_City_01",4.4,6.9,[0.5,0.45],z=(1.05,1.2),et=et("METACRITIC: 99","amarillo",[0.5,0.4],0.3)),
 v(LT,55.22,6.9,8.7), v(LT,63.22,8.7,9.5),
 im("Vice_City_27",9.5,12.6,[0.5,0.5],z=(1.2,1.05)),
 v(LT,26.42,12.6,13.9), v(PL,5.25,13.9,15.3), v(LT,40.48,15.3,17.1),
 im("Jason_and_Lucia_16",17.1,19.8,[0.5,0.45],z=(1.05,1.2),et=et("118 PERFECT SCORES","rosa",[0.5,0.4],0.3)),
 v(LT,7.02,19.8,22.6), v(LT,39.05,22.6,23.9), v(LT,32.85,23.9,24.6),
 im("Vice_City_15",24.6,26.6,[0.5,0.5],z=(1.18,1.05)),
 im("ULTIMATE_EDITION_01",26.6,28.6,[0.5,0.5],z=(1.05,1.18)),
 im("Leonida_Keys_01",28.6,30.6,[0.5,0.5],z=(1.18,1.05)),
 v(LT,35.12,30.6,31.9), v(LT,2.72,31.9,34.4), v(LT,73.85,34.4,36.9),
 im("Vice_City_26",36.9,39.0,[0.5,0.5],z=(1.05,1.18),et=et("YES OR NO?","amarillo",[0.5,0.45],0.3)),
 v(LT,67.12,39.0,40.4),
 im("Vice_City_08",40.4,43.6,[0.5,0.5],z=(1.18,1.05))]
def g(t,a,b,c,giro=False): return {"tipo":"golpe","texto":t,"desde":a,"hasta":b,"color":c,"giro":giro}
C=[{"tipo":"titulo","desde":0,"hasta":2.55,"lineas":[["THE BEST","amarillo"],["GAME","blanco"],["EVER MADE?","rosa"]],"pastilla":"GTA 6"},
 g("99",5.3,6.6,"amarillo"), g("ONLY ONE GAME",6.9,8.9,"rosa"),
 {"tipo":"pastillas","desde":9.8,"hasta":12.5,"items":[{"texto":"ZELDA: OCARINA OF TIME","fondo":"amarillo","desde":9.9,"y":760},{"texto":"1998","fondo":"rosa","color":"blanco","desde":11.4,"y":880}]},
 g("118 PERFECT",18.0,19.6,"amarillo"),
 {"tipo":"pastillas","desde":20.1,"hasta":23.6,"items":[{"texto":"IGN: 10","fondo":"amarillo","icono":"ok","desde":20.2,"y":760},{"texto":"GAMESPOT: 10","fondo":"rosa","color":"blanco","icono":"ok","desde":22.2,"y":880}]},
 {"tipo":"pastillas","desde":27.2,"hasta":30.6,"items":[{"texto":"GTA 4: 98","fondo":"amarillo","desde":27.3,"y":760},{"texto":"GTA 5: 97","fondo":"amarillo","desde":28.8,"y":880},{"texto":"GTA 6: 99","fondo":"rosa","color":"blanco","icono":"ok","desde":30.0,"y":1000}]},
 g("BEAT BOTH",31.0,32.6,"rosa",True),
 {"tipo":"cta","desde":40.6,"hasta":99,"lineas":["FOLLOW","FOR MORE GTA 6 SECRETS"]}]
P={"voz":"voz.mp3","palabras":"palabras.json","salida":"final.mp4","fuente":"Footage: Rockstar Games","marca":"VICECITY DAYS TV","musica":{"bpm":126,"volumen":0.3},
 "palabras_clave":["best","99","Metacritic.","one","Zelda,","1998.","perfect","ten.","98.","97.","beat","both","fight","Yes","no,","Follow","secrets."],
 "escenas":E,"capas":C}
json.dump(P,open("plan.json","w"),indent=1,ensure_ascii=False)
