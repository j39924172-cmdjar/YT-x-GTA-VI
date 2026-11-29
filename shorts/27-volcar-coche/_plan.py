import json
LT="../../videos/oficiales/GTAVI_Launch_Trailer.mp4"; PL="../../videos/oficiales/GTAVI_Pre-Load_Now.mp4"
def v(f,ini,a,b): return {"video":f,"inicio":ini,"desde":a,"hasta":b,"foco":[0.5,0.5],"zoom":[1.0,1.08]}
def im(n,a,b,foco,ff=None,z=(1.05,1.18),et=None):
    d={"img":f"capturas/{n}.jpg","desde":a,"hasta":b,"foco":foco,"foco_fin":ff or [foco[0]+0.02,foco[1]+0.02],"zoom":list(z)}
    if et: d["etiqueta"]=et
    return d
def et(t,f,fl,desde=0.2): return {"texto":t,"fondo":f,"pos":[540,1600],"desde":desde,"flecha":fl}
UE="ULTIMATE_EDITION_"
E=[v(LT,39.05,0,1.3), v(LT,47.02,1.3,2.15),
 im("Jason_Duval_05",2.15,4.0,[0.5,0.45],z=(1.1,1.25),et=et("WALK AWAY?","amarillo",[0.5,0.3],0.5)),
 v(LT,68.58,4.0,5.9),
 im(UE+"SAFEHOUSE_VEHICLES_01",5.9,7.5,[0.5,0.55],z=(1.1,1.25)),
 v(LT,40.48,7.5,9.3), v(LT,26.42,9.3,10.66), v(LT,59.95,10.66,12.4),
 im(UE+"GROTTI_CHEETAH_02",12.4,14.5,[0.5,0.55],z=(1.1,1.25)),
 im("Jason_Duval_04",14.5,17.4,[0.4,0.45],z=(1.1,1.25),et=et("OPEN THE APP","rosa",[0.4,0.25],0.4)),
 v(LT,47.02,17.4,19.2), v(LT,70.0,19.2,21.2), v(LT,11.95,21.2,22.9),
 v(LT,32.85,22.9,23.6), v(LT,63.22,23.6,24.3),
 im(UE+"SAFEHOUSE_VEHICLES_01",24.3,27.0,[0.35,0.5],ff=[0.6,0.5],z=(1.2,1.3),et=et("YOUR SAFEHOUSE","amarillo",[0.4,0.45],0.3)),
 im(UE+"GROTTI_CHEETAH_01",27.0,29.8,[0.5,0.55],z=(1.1,1.25),et=et("NOT REGISTERED","rosa",[0.5,0.45],0.6)),
 v(LT,39.05,29.8,31.1), v(LT,55.22,31.1,32.2),
 im(UE+"RIDEOUT_CUSTOMS_01",32.2,34.4,[0.5,0.55],z=(1.2,1.08),et=et("REGISTER IT","amarillo",[0.5,0.45],0.3)),
 v(LT,33.68,34.4,35.7), v(LT,27.88,35.7,37.1), v(LT,67.12,37.1,38.4), v(LT,71.0,38.4,40.2),
 v(LT,26.42,40.2,41.5), im("Vice_City_24",41.5,43.4,[0.5,0.5],z=(1.05,1.2)),
 im("Vice_City_08",43.4,46.7,[0.5,0.5],z=(1.18,1.05))]
def g(t,a,b,c,giro=False): return {"tipo":"golpe","texto":t,"desde":a,"hasta":b,"color":c,"giro":giro}
C=[{"tipo":"titulo","desde":0,"hasta":2.1,"lineas":[["WHAT IF JASON","amarillo"],["FLIPS HIS","blanco"],["CAR?","rosa"]],"pastilla":"GTA 6"},
 g("FLIP IT BACK",6.2,7.4,"rosa"), g("TOO FAR GONE",13.5,14.5,"amarillo"), g("SCOOTER BROS",16.38,17.6,"amarillo"),
 g("REGISTERED ONLY",25.5,26.9,"rosa",True),
 {"tipo":"pastillas","desde":17.9,"hasta":22.8,"items":[{"texto":"BRINGS IT","fondo":"rosa","color":"blanco","desde":17.94,"y":760},{"texto":"FIXES IT","fondo":"amarillo","icono":"ok","desde":21.0,"y":880}]},
 {"tipo":"pastillas","desde":34.6,"hasta":38.2,"items":[{"texto":"FLIP · WRECK · LOSE","fondo":"rosa","color":"blanco","desde":34.64,"y":760},{"texto":"CALL IT BACK","fondo":"amarillo","icono":"ok","desde":36.68,"y":880}]},
 {"tipo":"cta","desde":43.42,"hasta":99,"lineas":["FOLLOW","FOR MORE GTA 6 SECRETS"]}]
P={"voz":"voz.mp3","palabras":"palabras.json","salida":"final.mp4","fuente":"Footage: Rockstar Games","marca":"VICECITY DAYS TV","musica":{"bpm":130,"volumen":0.3},
 "palabras_clave":["Jason","flips","Don't.","flip","yourself.","gone.","Scooter","Bros","brings","fix","registered.","stolen","Nobody's","register","love.","Follow","secrets."],
 "escenas":E,"capas":C}
json.dump(P,open("plan.json","w"),indent=1,ensure_ascii=False)
