import json
LT="../../videos/oficiales/GTAVI_Launch_Trailer.mp4"; ON="../../videos/oficiales/GTAVI_Out_Now.mp4"; PL="../../videos/oficiales/GTAVI_Pre-Load_Now.mp4"
def v(f,ini,a,b): return {"video":f,"inicio":ini,"desde":a,"hasta":b,"foco":[0.5,0.5],"zoom":[1.0,1.08]}
def im(n,a,b,foco,ff=None,z=(1.05,1.18),et=None):
    d={"img":f"capturas/{n}.jpg","desde":a,"hasta":b,"foco":foco,"foco_fin":ff or [foco[0]+0.02,foco[1]+0.02],"zoom":list(z)}
    if et: d["etiqueta"]=et
    return d
def et(t,f,fl,desde=0.2): return {"texto":t,"fondo":f,"pos":[540,1600],"desde":desde,"flecha":fl}
E=[v(LT,35.12,0,1.3), v(LT,59.95,1.3,3.36),
 im("Jason_Duval_18",3.36,4.68,[0.6,0.45],z=(1.15,1.3)),
 im("Jason_and_Lucia_15",4.68,7.3,[0.25,0.7],z=(1.1,1.25),et=et("MARKED","rosa",[0.19,0.74],0.4)),
 v(ON,9.08,7.3,8.27),
 im("Raul_Bautista_02",8.27,10.38,[0.22,0.86],z=(1.15,1.3),et=et("CAN'T SPEND IT","amarillo",[0.2,0.88],0.3)),
 v(LT,33.68,10.38,11.72), v(LT,47.02,11.72,12.94),
 im("Boobie_Ike_01",12.94,15.5,[0.6,0.5],z=(1.1,1.25),et=et("A FENCE","amarillo",[0.6,0.4],0.8)),
 v(LT,27.88,15.5,16.97),
 im("VINTAGE_VICE_CITY_WEAPON_PATTERN_01",16.97,19.4,[0.2,0.6],z=(1.1,1.3)),
 v(LT,26.42,19.4,20.76), v(LT,63.22,20.76,21.52), v(LT,68.58,21.52,23.6),
 im("Jason_Duval_04",23.6,26.6,[0.4,0.45],z=(1.1,1.25),et=et("NO DEAL","rosa",[0.4,0.25],0.8)),
 v(LT,55.22,26.6,28.4), im("Vice_City_27",28.4,30.6,[0.5,0.5],z=(1.2,1.05)), v(LT,11.95,30.6,32.8),
 im("Raul_Bautista_02",32.8,35.3,[0.3,0.75],z=(1.3,1.15),et=et("USELESS PAPER","rosa",[0.25,0.85],0.6)),
 v(LT,58.55,35.3,36.6), v(LT,40.48,36.6,38.4), v(LT,35.12,38.4,39.7), v(PL,11.25,39.7,41.07),
 v(LT,39.05,41.07,42.4), im("Jason_and_Lucia_15",42.4,45.0,[0.5,0.45],z=(1.25,1.1)),
 im("Vice_City_08",45.0,49.5,[0.5,0.5],z=(1.18,1.05))]
def g(t,a,b,c,giro=False): return {"tipo":"golpe","texto":t,"desde":a,"hasta":b,"color":c,"giro":giro}
C=[{"tipo":"titulo","desde":0,"hasta":3.3,"lineas":[["WHAT IF JASON","amarillo"],["ROBS A","blanco"],["BANK?","rosa"]],"pastilla":"GTA 6"},
 g("MARKED",7.3,8.4,"rosa"), g("NOBODY TAKES IT",10.38,11.6,"amarillo"), g("FENCE",16.44,17.6,"amarillo"),
 g("CHAPTER 3",31.8,33.1,"rosa",True),
 {"tipo":"pastillas","desde":17.7,"hasta":21.4,"items":[{"texto":"MARKED BILLS","fondo":"rosa","color":"blanco","desde":17.8,"y":760},{"texto":"CLEAN CASH","fondo":"amarillo","icono":"ok","desde":19.32,"y":880}]},
 {"tipo":"pastillas","desde":38.0,"hasta":40.8,"items":[{"texto":"JAMMER FIRST","fondo":"amarillo","icono":"ok","desde":38.34,"y":760},{"texto":"THEN THE BANK","fondo":"rosa","color":"blanco","desde":39.34,"y":880}]},
 {"tipo":"cta","desde":45.62,"hasta":99,"lineas":["FOLLOW","FOR MORE GTA 6 SECRETS"]}]
P={"voz":"voz.mp3","palabras":"palabras.json","salida":"final.mp4","fuente":"Footage: Rockstar Games","marca":"VICECITY DAYS TV","musica":{"bpm":130,"volumen":0.3},
 "palabras_clave":["Jason","bank?","rich,","marked.","spend","Nobody","clean","fence,","dirty","trickier.","Dye","Jammer,","three.","useless","smart.","Follow","secrets."],
 "escenas":E,"capas":C}
json.dump(P,open("plan.json","w"),indent=1,ensure_ascii=False)
