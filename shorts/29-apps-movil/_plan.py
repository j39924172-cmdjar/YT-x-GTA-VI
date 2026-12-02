import json
LT="../../videos/oficiales/GTAVI_Launch_Trailer.mp4"; PL="../../videos/oficiales/GTAVI_Pre-Load_Now.mp4"
def v(f,ini,a,b): return {"video":f,"inicio":ini,"desde":a,"hasta":b,"foco":[0.5,0.5],"zoom":[1.0,1.08]}
def im(n,a,b,foco,ff=None,z=(1.05,1.18),et=None):
    d={"img":f"capturas/{n}.jpg","desde":a,"hasta":b,"foco":foco,"foco_fin":ff or [foco[0]+0.02,foco[1]+0.02],"zoom":list(z)}
    if et: d["etiqueta"]=et
    return d
def et(t,f,fl,desde=0.2): return {"texto":t,"fondo":f,"pos":[540,1600],"desde":desde,"flecha":fl}
E=[v(LT,11.95,0,1.4), v(LT,26.42,1.4,2.3),
 im("Jason_Duval_04",2.3,4.5,[0.4,0.45],z=(1.1,1.25),et=et("HIS PHONE","amarillo",[0.4,0.25],0.3)),
 v(LT,59.95,4.5,6.4), v(LT,39.05,6.4,7.7),
 im("ULTIMATE_EDITION_GROTTI_CHEETAH_01",7.7,10.1,[0.5,0.55],z=(1.1,1.25),et=et("WAINK SCAN","amarillo",[0.5,0.45],0.3)),
 v(LT,47.02,10.1,11.6), v(LT,40.48,11.6,13.3), v(LT,68.58,13.3,15.9),
 v(LT,26.42,15.9,17.2), v(LT,55.22,17.2,19.0), v(PL,11.25,19.0,20.3),
 im("Raul_Bautista_02",20.3,22.7,[0.22,0.86],z=(1.15,1.3),et=et("BUCKME","amarillo",[0.2,0.88],0.4)),
 v(LT,35.12,22.7,24.0), v(LT,63.22,24.0,24.75), v(LT,67.12,24.75,26.1),
 im("Jason_Lucia_Rooftop_phone",26.1,28.6,[0.5,0.45],z=(1.1,1.25),et=et("SNAPMATIC","rosa",[0.5,0.4],0.5)),
 v(LT,32.85,28.6,29.3), v(LT,73.85,29.3,31.0),
 im("Jason_and_Lucia_14",31.0,33.4,[0.5,0.45],z=(1.1,1.25)),
 v(LT,27.88,33.4,34.8), v(LT,40.48,34.8,36.4),
 im("Lucia_Caminos_12",36.4,38.0,[0.5,0.4],z=(1.15,1.25)),
 im("Jason_and_Lucia_16",38.0,40.6,[0.5,0.45],z=(1.1,1.25),et=et("MOST WANTED","rosa",[0.5,0.4],0.3)),
 v(LT,21.0,40.6,40.6), v(LT,30.0,40.6,40.6)]
E=[e for e in E if e["hasta"]>e["desde"]]
E+= [v(LT,47.9,40.6,41.5), v(LT,70.0,41.5,43.6), im("Vice_City_24",43.6,45.9,[0.5,0.5],z=(1.05,1.2)), im("Vice_City_08",45.9,49.4,[0.5,0.5],z=(1.18,1.05))]
def g(t,a,b,c,giro=False): return {"tipo":"golpe","texto":t,"desde":a,"hasta":b,"color":c,"giro":giro}
C=[{"tipo":"titulo","desde":0,"hasta":2.2,"lineas":[["WHAT IF JASON","amarillo"],["POSTS A","blanco"],["SELFIE?","rosa"]],"pastilla":"GTA 6"},
 g("BEST WEAPON",5.2,6.4,"amarillo"), g("SNAPMATIC",26.84,28.0,"rosa"), g("CAN'T POST",33.9,35.4,"rosa",True),
 {"tipo":"pastillas","desde":12.4,"hasta":23.9,"items":[{"texto":"SCOOTER BROS","fondo":"amarillo","icono":"ok","desde":12.54,"y":700},{"texto":"RYDEME: RIDES","fondo":"rosa","color":"blanco","desde":16.94,"y":820},{"texto":"BUCKME: BANK","fondo":"amarillo","icono":"ok","desde":22.32,"y":940}]},
 {"tipo":"cta","desde":46.0,"hasta":99,"lineas":["FOLLOW","FOR MORE GTA 6 SECRETS"]}]
P={"voz":"voz.mp3","palabras":"palabras.json","salida":"final.mp4","fuente":"Footage: Rockstar Games","marca":"VICECITY DAYS TV","musica":{"bpm":130,"volumen":0.3},
 "palabras_clave":["Jason","selfie?","weapon.","WAINK","worth.","Scooter","Bros","RydeMe","BuckMe,","Snapmatic.","can't","photo.","one.","wanted","Nothing.","Follow","secrets."],
 "escenas":E,"capas":C}
json.dump(P,open("plan.json","w"),indent=1,ensure_ascii=False)
