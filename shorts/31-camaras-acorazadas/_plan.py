import json
LT="../../videos/oficiales/GTAVI_Launch_Trailer.mp4"; PL="../../videos/oficiales/GTAVI_Pre-Load_Now.mp4"
def v(f,ini,a,b): return {"video":f,"inicio":ini,"desde":a,"hasta":b,"foco":[0.5,0.5],"zoom":[1.0,1.08]}
def im(n,a,b,foco,ff=None,z=(1.05,1.18),et=None):
    d={"img":f"capturas/{n}.jpg","desde":a,"hasta":b,"foco":foco,"foco_fin":ff or [foco[0]+0.02,foco[1]+0.02],"zoom":list(z)}
    if et: d["etiqueta"]=et
    return d
def et(t,f,fl,desde=0.2): return {"texto":t,"fondo":f,"pos":[540,1600],"desde":desde,"flecha":fl}
E=[v(LT,35.12,0,1.3), v(LT,59.95,1.3,2.0), v(PL,9.08,2.0,3.0),
 im("ULTIMATE_EDITION_PTT_STORE_01",3.0,4.0,[0.5,0.5],z=(1.1,1.2)),
 v(LT,59.95,4.0,6.2),
 im("Raul_Bautista_02",6.2,8.3,[0.25,0.8],z=(1.1,1.3),et=et("THE BIG MONEY","amarillo",[0.22,0.85],0.3)),
 v(LT,33.68,8.3,9.6), v(LT,47.02,9.6,11.4), v(LT,26.42,11.4,12.5),
 v(LT,68.58,12.5,15.6),
 im("Vice_City_27",15.6,18.4,[0.5,0.5],z=(1.05,1.2)),
 v(LT,39.05,18.4,19.7), v(LT,26.42,19.7,21.0),
 v(LT,60.3,21.0,23.6),
 im("Raul_Bautista_02",23.6,26.4,[0.25,0.8],z=(1.3,1.12),et=et("MARKED CASH","rosa",[0.22,0.85],1.0)),
 v(PL,9.08,26.4,27.4),
 im("ULTIMATE_EDITION_PTT_STORE_01",27.4,30.0,[0.5,0.5],z=(1.2,1.05)),
 im("Boobie_Ike_01",30.0,32.4,[0.5,0.45],z=(1.05,1.2),et=et("NO FENCE","rosa",[0.5,0.35],0.3)),
 v(LT,11.95,32.4,34.6), v(LT,40.48,34.6,36.4),
 im("Vice_City_08",36.4,39.0,[0.5,0.5],z=(1.05,1.15)),
 v(LT,35.12,39.0,40.3), v(LT,67.12,40.3,41.6), v(LT,55.22,41.6,43.4),
 im("Vice_City_24",43.4,44.8,[0.5,0.5],z=(1.05,1.15)),
 im("Vice_City_08",44.8,48.6,[0.5,0.5],z=(1.18,1.05))]
def g(t,a,b,c,giro=False): return {"tipo":"golpe","texto":t,"desde":a,"hasta":b,"color":c,"giro":giro}
C=[{"tipo":"titulo","desde":0,"hasta":2.0,"lineas":[["WHAT IF JASON","amarillo"],["ROBS A","blanco"],["VAULT?","rosa"]],"pastilla":"GTA 6"},
 g("THE VAULT",4.0,5.4,"amarillo"), g("CHAPTER 4",15.5,17.0,"amarillo"), g("MARKED",26.4,27.9,"rosa",True),
 {"tipo":"pastillas","desde":21.0,"hasta":23.8,"items":[{"texto":"REPEATABLE","fondo":"amarillo","icono":"ok","desde":22.4,"y":820}]},
 {"tipo":"pastillas","desde":36.3,"hasta":40.0,"items":[{"texto":"1 JAMMER","fondo":"amarillo","icono":"ok","desde":36.4,"y":700},{"texto":"2 CHAPTER 4","fondo":"rosa","color":"blanco","desde":37.6,"y":820},{"texto":"3 THE VAULT","fondo":"amarillo","icono":"ok","desde":39.0,"y":940}]},
 {"tipo":"cta","desde":44.8,"hasta":99,"lineas":["FOLLOW","FOR MORE GTA 6 SECRETS"]}]
P={"voz":"voz.mp3","palabras":"palabras.json","salida":"final.mp4","fuente":"Footage: Rockstar Games","marca":"VICECITY DAYS TV","musica":{"bpm":130,"volumen":0.3},
 "palabras_clave":["vault?","vault.","biggest","never","chapter","four,","optional","again.","marked.","useless.","fence","Jammer","first.","next.","Follow","secrets."],
 "escenas":E,"capas":C}
json.dump(P,open("plan.json","w"),indent=1,ensure_ascii=False)
