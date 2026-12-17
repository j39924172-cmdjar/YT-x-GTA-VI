# Registro de cambios (para pasar a la otra sesión de Claude)

## 29/11/2026 · Largo 02 producido con un clic (encargo ri9knsvf2rf8rvptxpzz)
- «Every Way to Make Money in GTA 6, Ranked» → título recomendado «How Jason Gets Rich in GTA 6: 11 Ways Ranked 💰» (La Bestia 8,2; «Every» no era verdad). Referencia elegida por el equipo: @HyxxGaming «What's the Point of Making Money in GTA 6?» (solo metadatos, vídeo no visto).
- `largos/02-dinero-ranking/`: 11 puestos verificados en 4 niveles + ranking D-S + la regla del dinero (efectivo, BuckMe, Family Savings). 1.970 palabras, Fenrir (gancho 1,15 y cuerpo 0,76), 12:10, 1080p, −14 LUFS. `construir_plan.py`, `plan.json`, `capitulos.txt`, `publicacion.md`, `miniatura-prompt.md`, `fase1-estilo.md`, `guion.md`.
- `shorts/montaje_largo.py`: el título de golpe se encoge para caber en pantalla.

## 22/11/2026 · Largo 01 producido con un clic
- Regla de Adam: vídeos largos con UN CLIC (el equipo hace todo). Anotado en `docs/prompt-largos.md`, `docs/produccion-largo.md` y `CLAUDE.md`.
- Nuevo `shorts/voz_larga.py` (Kokoro por párrafos con pausas) y `shorts/montaje_largo.py` (horizontal 1920×1080, contador redondo, pastillas, tarjetas de capítulo y de lista, render en paralelo, .srt, −14 LUFS).
- `largos/01-secretos-semana/`: guion de 18 secretos verificados (`voz.txt`), `construir_plan.py`, `plan.json`, `capitulos.txt`, `publicacion.md`, `miniatura-prompt.md`. Vídeo de 12:22.

## 22/11/2026 · Largo 01: FASE 1 v2 con las capturas de Adam
- `largos/01-secretos-semana/fase1-estilo.md` rehecho con 9 capturas de transcripción y 6 fotogramas de la referencia (T5G, «30 Secrets & Easter Eggs In GTA 6!»): observado vs inferido, esencial vs tema, guía de estilo propia (contador redondo con anillo, gancho 7 s, capítulos).
- Problema: la referencia usa partidas grabadas; opciones A/B/C para Adam. Apuntado en `estado/charla` y en el encargo.

## 18/11/2026 — Sesión de Claude Code
- Documento maestro guardado en `docs/vicecity-estado.md` y resumen en `CLAUDE.md`.
- Reparto por departamentos en `docs/departamentos.md`.
- **Short 03 "Meet GTA 6's 2 Criminals in 30 Seconds" producido** (29,6 s, 1080×1920, 30 fps, −14,7 LUFS integrado). Carpeta `shorts/03-jason-lucia/`.
  - Datos verificados en la **fuente primaria**: rockstargames.com/VI/only-in-leonida (las antiguas URL /VI/people/... ya no existen). Detalle y citas literales en `investigacion.md`.
  - Dato nuevo con gancho: la madre de Lucia sueña con una vida mejor "since their days in Liberty City" (la ciudad de GTA IV).
  - Descartado por no estar en la fuente: "primera protagonista femenina de la saga" y el cambio de personaje en cualquier momento.
  - Voz: Higgsfield `text2speech_v2` / `elevenlabs` / Dylan (1,65 créditos o ilimitado, según la prueba Ultra). Lista en menos de 1 minuto.
  - Capturas usadas: Jason_Duval_01/02/03/04/06, Lucia_Caminos_01/02/03/04/05, Leonida_Keys_01/02/04. Evitada Lucia_Caminos_06 (discoteca), por el mismo criterio que Vice_City_07.
- **Plantilla de montaje reutilizable** `shorts/montaje.py` + `shorts/tiempos.py` (cada Short se define en un `plan.json`):
  - Implementa la sección 4.4: Ken Burns con cortes de ~2,2 s, degradados, "FACT n/3" con contador de barra, pastillas rosa/amarillo con ✅/❌, flechas rojas animadas que apuntan a un punto de la captura, tarjeta de ruta animada, subtítulos de 1-2 palabras con la palabra clave en amarillo (tiempos de faster-whisper y texto tomado del guion, así que no hay erratas), destello en cada corte, marca arriba a la derecha y fuente en pantalla.
  - Ritmo electrónico **generado por código** (sin derechos de terceros), con sidechain bajo la voz y loudnorm −14 LUFS.
  - Tipografías libres (OFL): Anton y Montserrat, en `shorts/fuentes/`.
  - El montaje se hace en este entorno de Claude Code (≈45 s por Short) en lugar del sandbox de Higgsfield: misma tecnología (Python + Pillow + ffmpeg) y sin colas.
- **Entorno de nube "YT-x-GTA-VI"** con acceso a videogameschronicle.com, rockstargames.com, el CDN de Higgsfield y Hugging Face (para faster-whisper).

## 18/11/2026 (tarde) — Sesión de Claude Code
- **Short 04 "GTA 6's Map Is Real Florida… Except ONE Place" producido** (31,7 s, −14,3 LUFS). Carpeta `shorts/04-florida-real/`.
  - Gancho del banco corregido para que sea 100 % cierto: en vez de "They copied a real state" (no demostrable), "Their own website calls Leonida 'the sunshine state'" (cita literal de rockstargames.com/VI/only-in-leonida; es el apodo de Florida).
  - Datos: Grassrivers ↔ Everglades, "River of Grass" (NPS); Ambrosia (refinería Allied Crystal, según Rockstar) ↔ Clewiston "America's Sweetest Town" y la quema de caña antes de la cosecha; Mount Kalaga ↔ Florida no tiene montañas: Britton Hill mide 345 ft y es el punto más alto más bajo de los 50 estados.
  - Primera **comparativa IN GAME / REAL LIFE**: Leonida_Keys_01 frente a una foto real del Seven Mile Bridge (U.S. DOT, dominio público, con crédito en el vídeo y en la descripción).
- **Hallazgo:** las capturas oficiales en 4K también están en rockstargames.com (`/VI/_next/static/media/...jpg`), cada una con la descripción de Rockstar. Catálogo de 86 imágenes en `docs/catalogo-imagenes.md`, incluidas las nuevas de la galería de lanzamiento (Vice_City_13–27, Grassrivers_07–08, Leonida_Keys_07…).
- **Plantilla** `shorts/montaje.py`: capas nuevas "tarjeta" (dato con contador animado, p. ej. 0 → 345 FT) y "comparativa" (pantalla partida juego/real).
- **Banco de ideas** `docs/banco-ideas.md` con 4 ideas verificadas en la web oficial: Vercetti Estate (Vintage Vice City Pack), Cal Hampton y los pájaros, Brian Heder el contrabandista, y los jefes de banda.
- **Investigación automática cada 2 días** (Jarvis + Nobita): tarea programada "Investigación GTA 6 cada 2 días", a las 10:23 hora de Madrid, que añade ideas verificadas al banco y hace push. Procedimiento en `docs/departamentos.md`.
- Wikimedia Commons limita mucho las descargas (error 429): solo se pudo bajar 1 de 5 fotos reales. Para fotos reales, mejor pocas y elegidas.

## 18/11/2026 (noche) — Producir un Short con solo escribir el título
- La **oficina virtual** pasa a ser la "HQ" de VICECITY DAYS TV, con la paleta de marca. Panel **Nuevo Short**: título, ideas del banco con un toque y botón **Producir Short**; seguimiento de los 8 pasos con el equipo animado e historial de encargos. Se retira el sistema antiguo en español (vídeos largos).
- Al pulsar Producir, la oficina lanza la tarea "Producir Short" (conector Claude Code), que manda el título a la sesión de producción de Claude Code (la que tiene Higgsfield, la plantilla y el entorno con acceso a Rockstar). Esa sesión sigue `docs/produccion-short.md`: verifica datos, escribe el guion, pone la voz de Dylan, monta, revisa fotogramas, entrega el MP4 al chat y al móvil con título, descripción y comentario fijado, y lo guarda en GitHub.
- Limitación descubierta: las tareas que abren una sesión NUEVA no pueden llevar conectores en esta organización (no tendrían Higgsfield). Por eso la producción va siempre a la misma sesión.
- **Coste real de la voz:** unos 1,6 créditos de Higgsfield por Short. La prueba ilimitada NO cubre `text2speech_v2`. Saldo tras los Shorts 03 y 04: 6,85 créditos (unos 4 Shorts más).
- Entorno de nube: script de preparación que instala Pillow, numpy y faster-whisper al arrancar.
- Oficina: 32 pruebas automáticas (`node oficina/test_oficina.js`).
- La investigación cada 2 días ahora se ejecuta en la sesión principal (tarea `trig_01KUgBNkFNc643SCwefs2Pif`). La primera prueba en una sesión nueva investigó bien, pero no pudo hacer push (repositorio no autorizado en sesiones nuevas). Esa investigación se perdió al borrar la tarea antigua: borrar una tarea programada borra también sus sesiones.
- **Arreglo del botón Producir:** el primer intento falló porque la página no podía usar el conector "Claude Code Remote" en la cuenta de Antonio. Además, la oficina apuntaba como "en cola" encargos que nunca salieron (el fallo estaba en cómo trataba los errores dudosos). Ahora el encargo va como comentario "Send to Claude" (sin conectores), el progreso se guarda en la base de datos de la página y, si el envío falla, el encargo queda "no enviado" con la frase para pegar en el chat. 31 pruebas automáticas.

## 18/11/2026 (noche) — Short 05 desde la oficina (primer encargo real)
- Antonio pidió desde la oficina "Every GTA 6 Gang Leader in 30 Seconds". El encargo llegó como comentario y la oficina mostró los 8 pasos en directo.
- **Título ajustado** a "3 GTA 6 Crime Bosses in 30 Seconds": Rockstar no llama "gang leader" a nadie y no hay lista oficial de "todos", así que "Every" no era verificable. Datos de Boobie Ike, Raul Bautista y Brian Heder, citados de rockstargames.com/VI/only-in-leonida.
- 27,9 s, −14,3 LUFS, 12 capturas oficiales de Rockstar (sin la de las bailarinas). Carpeta `shorts/05-crime-bosses/`. Voz: 1,6 créditos de Higgsfield.

## 18/11/2026 (noche) — Investigación diaria y repaso del canal
- El dueño del canal se llama **Adam** (no Antonio). Las tareas y los resúmenes van dirigidos a Adam.
- Ritmo decidido: **2 Shorts al día**. La investigación pasa de cada 2 días a **diaria** (10:23 Madrid) e incluye el repaso del canal.
- Nueva herramienta `shorts/canal.py`: lee los datos públicos de @vicecitydaystv (sin contraseñas ni claves) y guarda el historial en `docs/canal-estadisticas.json`. Primer registro: 1 suscriptor, 3 Shorts públicos, 328 visualizaciones (298 del Short de horarios de lanzamiento).
- Entorno de nube: se permite `www.youtube.com` para leer el canal.
- Las estadísticas privadas (vistos frente a deslizados, retención) las pasa Adam con capturas de YouTube Studio.

## 18/11/2026 (noche) — Prueba de voz gratuita
- Adam quiere no pagar nada aparte de Claude. Higgsfield: el plan Starter (19 $/mes, 270 créditos) no le aparece mientras dure la prueba de Ultra (hasta el 21/11); lo gratis de sus campañas no funciona desde Claude (MCP) y no incluye voz.
- Prueba con **Kokoro** (voz de código abierto, gratis, funciona en la sesión con kokoro-onnx y el modelo de Hugging Face). Comparativa `shorts/05-crime-bosses/comparativa_voces.mp3`: Dylan / Michael / Fenrir / Puck. Pendiente de que Adam elija; el sistema sigue con Dylan hasta entonces.

## 19/11/2026 — Investigación diaria nº 1 (día de lanzamiento de GTA 6)
- **Canal:** 1 suscriptor (+0). 1.560 visualizaciones (+1.232 desde ayer). El Short de Florida ("…Except ONE Place") pasa de 22 a **1.100** visualizaciones: el formato "juego frente a mundo real" es el que mejor funciona. Horarios de lanzamiento: 403 (+105). Jason y Lucia: 57 (+49).
- **Novedades:** GTA 6 sale hoy (19/11) en PS5 y Xbox Series X|S. Metacritic 99 y "best-reviewed video game ever" según Bloomberg; IGN y GameSpot 10/10. Hasta 212 GB; 79,99 $ / 99,99 $ en EE. UU. (Forbes).
- **Banco:** ideas 7 (mejor valorado de la historia), 8 (212 GB) y 9 (Real Dimez). Recomendadas para hoy: 7 y 8 (noticias del lanzamiento, caducan rápido).
- El Newswire de Rockstar se carga con JavaScript: `curl` no ve los artículos. Las novedades se verifican con medios fiables.
- **Voz gratuita:** `shorts/voz_gratis.py` (Kokoro, voz `am_fenrir`). Short 05 rehecho con ella (`plan_gratis.json`, `final_gratis.mp4`) para que Adam lo compare con Dylan. El sistema sigue con Dylan hasta que Adam decida.

## 19/11/2026 — Piloto automático en la oficina
- Arriba a la derecha de la oficina hay dos **temporizadores**: "Nueva investigación" (cada día a las 10:23, Madrid) y "Repaso del canal" (cada 6 h: 00:47, 06:47, 12:47, 18:47). Al llegar a cero muestran "Trabajando ahora…" y el equipo lo hace solo, sin pedir permiso.
- Paneles nuevos: **"Cómo va el canal"** (suscriptores, visualizaciones y cada Short, con el cambio desde el repaso anterior) y **"Última investigación"** (resumen e ideas; las ideas recomendadas pasan solas a los botones de "Nuevo Short").
- Datos en la base de datos de la oficina: `estado/canal` y `estado/investigacion` (solo los ve Adam).
- Tareas programadas: "Investigación GTA 6 (diaria)" (`trig_01KUgBNkFNc643SCwefs2Pif`) y nueva "Repaso del canal (cada 6 h)" (`trig_017hV7C4vxR4x2DuzQiHRZGF`). `shorts/canal.py --oficina` prepara el documento para la oficina.
- Oficina: 42 pruebas automáticas, incluido el cambio de hora de verano.

## 19/11/2026 — Entrenamiento del equipo: manual magistral y examen
- **Manual magistral** `docs/manual-shorts.md`: las 10 reglas de oro y, para cada uno de los 12 trabajadores, lo que domina, lo que nunca hace y su examen. Incluye la tabla de lecciones con los datos reales del canal: "juego vs real" (Florida, 1.200 visualizaciones) > noticia útil (403) > personajes (57).
- **Examen automático** `shorts/examen.py` (52 pruebas repartidas entre los 12): `python shorts/examen.py shorts/NN-x` o `--todos`. Con un solo ✗ el Short no se entrega. Probado con un Short malo hecho a propósito: lo suspende (6,2/10, 15 fallos).
- **Calibrado con datos reales:** el Short de Florida (el que más funciona) suspendía "ritmo de voz" (2,5 palabras/s) y "gancho concreto" (negación). Las reglas se ajustaron a lo que funciona.
- Resultados: Short 03 9,6 · Short 04 9,4 · Short 05 10. Los tres APTOS. Se añadió `**Formato:**` a sus fichas.
- `docs/produccion-short.md`: el paso 6 exige aprobar el examen y el paso 7 anota el formato.
- Oficina: la ficha de cada trabajador tiene sus nuevos conocimientos para Shorts (antes eran de la fase de vídeos largos en español) y su nota en el examen.

## 19/11/2026 — Rediseño profesional de la oficina (VICECITY DAYS HQ)
- Nueva oficina con aspecto de **consola de productora**. Sustituye a la oficina isométrica con muñecos.
  - Barra superior con la marca, la hora de Madrid y el estado del equipo.
  - Indicadores del día: los 2 temporizadores del piloto automático, suscriptores, visualizaciones, Shorts publicados y nota media del examen.
  - **Plantilla** por los 6 departamentos: cada persona con su avatar, su rol, **qué está haciendo ahora mismo** (según el paso del encargo, el piloto automático o su último trabajo) y su nota del examen. Al tocarla se abre su ficha: su trabajo, lo que domina, lo que nunca hace, su examen y sus últimos trabajos.
  - **Cadena de producción** en 4 columnas: Ideas → En producción → Listos para subir → Publicados.
  - **Cómo va el canal**, con gráfico de visualizaciones; **Actividad** en directo; **Última investigación**.
- Mejoras internas:
  - Colección `actividad` en la base de datos de la oficina: el equipo anota cada trabajo (`docs/produccion-short.md`) y las dos tareas automáticas también.
  - `estado/equipo` con las notas del examen (`shorts/examen.py --todos --oficina`) y la serie del canal para el gráfico (`shorts/canal.py`).
  - Todo es privado: solo lo ve Adam.
- 44 pruebas automáticas en móvil, iPad, portátil y escritorio (`node oficina/test_oficina.js`).

## 19/11/2026 — Cámara en directo en la oficina
- Nueva sección **"Cámara en directo"** (arriba de la oficina) y cámara dentro de la ficha de cada persona: escena animada de la persona en su mesa de la productora (ventana con Vice City de noche, letrero de neón, reloj con la hora real).
- Cuando trabaja, teclea y su pantalla muestra su tarea: radar de tendencias (Jarvis), fuentes verificándose (Nobita), guion escribiéndose (El Chapo), títulos (Torrente), curva de retención (Pablito), móvil vertical (Victillor), capturas con flecha roja (Nil), onda de voz (Cristiano, que además habla al micro), línea de tiempo (Georgina), subida con hashtags (Guerrero), fotogramas aprobados (Almudena) y gráficas (Taison). Un bocadillo dice lo que hace.
- Cuando no tiene trabajo, se recuesta, parpadea, se queda pensando y el café humea; la pantalla muestra el salvapantallas de la marca.
- Respeta "reducir movimiento" del sistema. 51 pruebas automáticas.

## 19/11/2026 — Cámara en directo más realista: cada uno con su puesto de trabajo
- Personas mejor dibujadas: proporciones, cuello, oreja, ojos con brillo, cejas, barba en algunos, gafas (Nobita, Taison), cascos (Cristiano, Georgina) y auricular de dirección (Almudena). Ambos brazos con manos; silla de oficina con ruedas; flexo, sombras, brillo de la pantalla en la cara y viñeta.
- Equipo de cada puesto:
  - Jarvis: dos monitores (radar y noticias), móvil que vibra y mapa de Leonida en la pared.
  - Nobita: documentos, lupa y estantería.
  - El Chapo: portátil, libreta y corcho con el guion.
  - Torrente: pizarra con pósits de títulos.
  - Pablito: dos monitores y tele con gráficas.
  - Victillor: trípode con aro de luz y móvil grabando.
  - Nil: tableta gráfica con lápiz y muestras de color.
  - Cristiano: cabina con paneles acústicos, micro de estudio con filtro antipop e interfaz de audio.
  - Georgina: mesa de edición con dos monitores y altavoces.
  - Guerrero: portátil, monitor y calendario de publicación.
  - Almudena: claqueta y tele.
  - Taison: dos monitores y tele de estadísticas.

## 19/11/2026 — El equipo trabaja siempre y se ve su pantalla real
- **Preproducción real:** Shorts 06 "GTA 6 Just Tied the Best Score in History" (Metacritic 99 empatado con Ocarina of Time; IGN y GameSpot 10/10; GTA 5 se quedó en 97) y 07 "GTA 6 Needs 212 GB. Will It Fit?" (212 GB; PS5 con 667 GB útiles; 79,99 $ / 99,99 $). Cada uno con investigación verificada, guion, títulos, capturas y ficha. Falta voz y montaje.
- Verificación: las primeras búsquedas devolvían páginas anteriores a las críticas ("sin nota"); se descartaron y se confirmó el 99 con GameDaily, Vice, Bloomberg y otros.
- **Nueva tarea "Preproducción continua (sin esperar órdenes)"** 5 veces al día: mantiene hasta 4 Shorts preparados, actualiza la agenda y la actividad. No gasta créditos.
- **Oficina:** los 12 están siempre trabajando en su tarea real (`estado/agenda`). Su monitor y una **pantalla ampliada** junto a la cámara enseñan el contenido real escribiéndose (guion, títulos, fuentes con ✓, capturas, plan de montaje, ficha, números del canal). 53 pruebas automáticas.

## 19/11/2026 — Material oficial nuevo: clips de vídeo y 90 imágenes
- **Vídeos oficiales** que Rockstar publica para descargar en rockstargames.com/VI: Launch Trailer (89 s, 4K), Pre-Load Now (29 s) y Official Cover Art (33 s). `python shorts/clips.py descargar` los baja a `videos/oficiales/` (fuera de git). An Extended Look (14 GB) no cabe: pendiente.
- **Biblioteca de planos** `docs/catalogo-videos.md/.json`: 45 planos detectados automáticamente, 26 utilizables; 19 marcados ❌ (logo oficial de GTA VI o de Rockstar, clubes, ducha, arma a cámara, planos negros o muy oscuros).
- **Plantilla de montaje** `shorts/montaje.py`: nueva escena de vídeo (`"video"` + `"inicio"`), recorte vertical 9:16 alrededor del foco con empuje suave. Probada: 13 s en 1 minuto.
- **Examen**: 3 pruebas nuevas cuando hay vídeo (sin planos prohibidos, crédito "Footage: Rockstar Games", planos ≤ 3,5 s).
- **Catálogo de imágenes**: +90 oficiales tras el lanzamiento (personajes, Ultimate Edition, fondos en vertical *_phone/*_portrait*). Total 176.
- Política de Rockstar: permite usar su material en vídeos de fans "no comerciales" y se reserva retirarlo; se mantiene el crédito y el aviso de canal no oficial. No se usan clips de otros creadores ni filtraciones.

## 19/11/2026 — Títulos recomendados con traducción al español
- La sección de títulos recomendados de la oficina ("Nuevo Short", "Cadena de producción" y "Última investigación") se alimenta de `estado/investigacion` e incluye ya los Shorts preproducidos (06 y 07) y las mejores ideas del banco. Cada título va en inglés y, debajo, su traducción al español ("ES · …"), con su estado (p. ej. "Preproducido · Short 06").
- Las tareas de investigación diaria y de preproducción continua actualizan esa lista cada vez, siempre con la traducción (`es`).
- `docs/banco-ideas.md`: títulos con su traducción y estado 📝 preproducido. Oficina: 55 pruebas automáticas.
- Oficina: selector de **voz** en "Nuevo Short" (Fenrir gratis / Dylan de Higgsfield). El encargo lleva `Voz: …` y el procedimiento la respeta; si el título ya está preproducido se salta directamente a la voz.

## 19/11/2026 — Más títulos: trucos y curiosidades
- Investigación de trucos y curiosidades del lanzamiento (sin spoilers). 7 temas ✅ con 2 medios fiables o más: modo Focus (L3+R3), la policía sigue pistas, perder el dinero al morir, el huevo de Pascua de la torre, el piso de Dexter (hallazgo de fans), el perro en moto de agua y el truco de 250.000 $. 4 temas 🟡 esperan un segundo medio (edificios azul oscuro, empujar barcos, viaje rápido por 100 $, ovni). Bigfoot descartado por spoiler. El tope de 20.000 $ en mano no está confirmado: no se dice.
- Oficina: 13 títulos recomendados, cada uno con traducción al español y etiqueta de tipo (truco, curiosidad, noticia). Se ven hasta 8 en "Nuevo Short" y en la cadena; todos en "Última investigación".
- La investigación diaria prioriza trucos y curiosidades (mínimo 3 de cada 4-6 ideas) y repasa las 🟡. El examen acepta el formato "truco". 56 pruebas.

## 19/11/2026 — Short 08 (primer truco, primer Short con vídeo y voz gratis)
- Encargo de la oficina: "Never Die With Cash in Your Pocket in GTA 6" con voz Fenrir. 27,9 s, examen 9,8/10 (APTO). Carpeta `shorts/08-dinero-al-morir/`.
- Datos (2+ medios): perder el dinero en mano al morir o ser detenido; ingresarlo con la app BuckMe en cualquier cajero (buscador de cajeros); Family Savings no se puede sacar nunca.
- Primer montaje con clips del Launch Trailer. La revisión de fotogramas pilló el logo oficial al final del tráiler: el plano LT32 se separó en LT32 (piscina, ✅) y LT33 (logo, fecha y plataformas, ❌).
- `shorts/voz_gratis.py`: la velocidad puede bajar hasta 0,78 (mejor alargar el guion que hablar despacio). `shorts/montaje.py`: la capa "fact" admite `"etiqueta": "TIP"` para los trucos.
- 19/11 15:53 · Preproducción continua: preparados el **Short 09** "Press Both Sticks in GTA 6 Right Now" (modo Focus) y el **Short 10** "GTA 6 Hid a Real Easter Egg on Top of a Tower". Ya hay 4 preproducidos (06, 07, 09, 10). Agenda, títulos recomendados y actividad actualizados en la oficina.

## 19/11/2026 — Pantalla limpia: sin línea de fuentes ni créditos abajo
- Decisión de Adam: no quiere en los Shorts la línea pequeña de abajo ("Footage: Rockstar Games · Tips: …"). `shorts/montaje.py` ya no la pinta (solo con `"mostrar_fuente": true`). Las fuentes, el crédito de Rockstar y el aviso de canal no oficial siguen en la descripción.
- Nota para la otra sesión: el documento maestro hablaba de "fuente en pantalla" (sección 3); manda la decisión de Adam. CLAUDE.md, manual, procedimiento y examen actualizados (el examen ahora exige pantalla limpia y el crédito en la descripción).
- Re-montados sin la línea: Short 08 y Short 05 (las dos voces). Los 03 y 04 ya estaban subidos.
- 19/11 18:53 · Preproducción continua: ya hay 4 preproducidos (06, 07, 09, 10), no se preparan más. Repaso: datos vigentes; la nota del 06 se vuelve a comprobar justo antes de producir (las búsquedas mezclan páginas previas al lanzamiento).
- 19/11 21:53 · Preproducción continua: cola llena (06, 07, 09, 10). Repaso de las ideas 🟡: el viaje rápido pasa a ✅ reformulado ("GTA 6 Has Fast Travel. It's Hidden in Your Phone", app Ryde Me; sin el precio de 100 $, no confirmado). Los edificios azul oscuro siguen 🟡.

## 19/11/2026 (noche) — Short 11: The $250,000 Cheat Code in GTA 6
- Encargo de la oficina con voz Fenrir. 26,5 s, examen 9,8/10. Carpeta `shorts/11-truco-250k/`.
- Datos con 5 medios (Kotaku, Vice, Screen Rant, GTABase, Beebom): el código ↑ → ↓ ← ↑ ← ↓ →, se desbloquea al acabar la historia y usar trucos desactiva trofeos y guardado en esa sesión (el dinero no pasa a la partida principal).
- El examen pilló una frase de más de 22 palabras: se partió y se regeneró la voz (gratis). Gancho acortado ("a quarter million") para que dure menos de 3 s.
- 20/11 09:53 · Preproducción continua: cola llena (06, 07, 09, 10). Con la lección del Short 11 (truco, +801 en 6 h), los trucos pasan a ir primero en los títulos recomendados: 09 "Press Both Sticks" y "The Cops in GTA 6…" marcados para producir hoy.

## 20/11/2026 — Investigación diaria nº 2
- Lección del canal: el truco de 250.000 $ (Short 11) +801 visualizaciones en 6 h; los trucos de dinero y mecánicas ocultas van primero.
- Ideas nuevas: 21 "This GTA 6 Parrot Knows Where the Money Is" ✅ (GTABoom, TechWiser, Mashable), 22 "In GTA 6, Your Car Door Is a Weapon" ✅ (GTABase, Yahoo). En espera 🟡: cajas fuertes con cualquier explosión, sentarse en cualquier sitio, peatón que llama a su abogado. Descartado ❌: dar la vuelta al coche (medios contradictorios). Ventas del primer día: aún no hay cifras oficiales (solo previsiones).
- Recomendadas hoy: el loro (truco de dinero) y el 09 "Press Both Sticks" (ya preproducido).
- 20/11 12:53 · Preproducción continua: cola llena (06, 07, 09, 10). Almudena propone cambiar el 07 (212 GB, noticia que caduca) por el truco del loro (idea 21). Pendiente de Adam.

## 20/11/2026 — Oficina v3 (solo YouTube)
- **Radar de tendencias** (`shorts/tendencias.py`, `estado/tendencias`): sugerencias reales del buscador de YouTube, Shorts de GTA 6 más vistos ahora (solo para ver formatos, nunca copiar) y nota 🔥 0-10 de demanda en cada título recomendado. La investigación diaria lo actualiza.
- **Listo para subir** (`shorts/publicar.py`, `estado/publicar`): vista previa del vídeo, botones para copiar título, descripción y comentario fijado, «✅ Ya lo he subido» (`subidos/<carpeta>`). Lo refresca el repaso del canal cada 6 h.
- **Tu opinión** 👍/👎 + nota por Short (`opiniones/<carpeta>`): las tareas automáticas la leen antes de trabajar.
- **Camino a monetizar**: barras de 500/1.000 suscriptores y 3M/10M visualizaciones de Shorts.
- **Producir los preparados de una vez** (lote): un solo comentario con N encargos.
- Reglas nuevas en el manual y el procedimiento: series con número y **bucle perfecto** (el examen avisa si la última frase no retoma el gancho).

## 20/11/2026 — Títulos recomendados con lo que más se busca en YouTube (📡)
- El radar dice que lo más buscado es ganar dinero rápido, cambiar a Lucia, conseguir coches y trucos para empezar. Ideas nuevas verificadas en el banco: 26 "GTA 6 Money Tricks #2: Stop Robbing Stores" ✅, 27 "Money Tricks #3: Dive for Free Treasure" ✅, 28 "You Can't Buy Cars in GTA 6" ✅, 29 "How to Switch to Lucia in GTA 6" ✅, 30 "3 GTA 6 Tips the Game Never Tells You" 🟡.
- La oficina muestra la etiqueta 📡 tendencia y la búsqueda que lo demuestra (campo `tendencia` en `estado/investigacion`). Recomendadas hoy: 09 Press Both Sticks (🔥 10) y Cómo cambiar a Lucia (🔥 6,9).
- La investigación diaria empieza ahora por el radar y convierte las 2-3 búsquedas con más demanda en ideas verificadas.

## 20/11/2026 — X (Twitter) y YouTube como fuentes
- `shorts/tendencias.py` añade el canal oficial de Rockstar en YouTube (RSS), los vídeos de GTA 6 más vistos de la semana y las publicaciones de X (`--x x.json`, que la investigación rellena con WebSearch en x.com porque la red no deja entrar en x.com directamente).
- La oficina muestra en el Radar tres listas nuevas: ▶ Rockstar en YouTube, ▶ lo más visto de la semana y 𝕏 X con ✅ oficial / 🟡 rumor / ❌ bulo tachado.
- Primer bulo detectado: "Rockstar pide perdón y saca un parche el 25 de noviembre" (nota de la comunidad lo desmiente). No usar.
- Vídeo oficial nuevo en YouTube: "Grand Theft Auto VI Now Available" (19/11); la investigación de mañana lo añade al catálogo de clips.
- Regla reforzada (Adam): las fuentes, también X y YouTube, van SOLO en la descripción, nunca en pantalla.

## 20/11/2026 — Ideas virales, canales que explotan y «Lo que hemos hablado»
- `shorts/espia.py` + `docs/referentes.json`: estudia canales de referencia (mediana, Shorts que explotan ×N, formato detectado). Referentes que pasó Adam: @COLETHEMANGTA6 y @GTASixers_Info.
- Oficina: 💥 Ideas virales (`estado/virales`, botón «🎬 Producir esta»), 🕵️ Canales que explotan (`estado/referentes`, botón «Que lo estudie el equipo» → comentario "Estudiar referente — <url>") y 🗒️ Lo que hemos hablado (`estado/charla`).
- 6 ideas virales nuevas (31-36 del banco), 5 con datos verificados. Recomendada hoy: «5 Things in GTA 6 That Are TOO Real» (🔥 10).
- Regla nueva en CLAUDE.md: todo lo hablado con Adam en el chat va siempre a `estado/charla`.

## 20/11/2026 — Short 12 entregado: «5 Things GTA 6 Does That GTA 5 Never Could»
- Encargo de Adam desde la oficina (idea viral, formato GTA 6 contra GTA 5 de @COLETHEMANGTA6). 5 datos verificados: puerta del coche como arma, gimnasio, sin testigo ni alarma no hay policía, 6 estrellas, Lucia primera mujer protagonista de un GTA en 3D. Descartados gasolina y límite de armas (🟡).
- Voz Fenrir (28,7 s), examen 9,7 APTO, −14,2 LUFS. Vista previa en «Listo para subir».
- `shorts/examen.py`: las listas («5 Things…») llevan tantos datos como diga el título (3 a 5).
- 20/11 15:55 · Preproducción continua: cola llena (06, 07, 09, 10). Bucle perfecto añadido a los 4 guiones. Propuesta: cambiar el 07 (🔥 0,4) por «5 Things in GTA 6 That Are TOO Real» (🔥 10) y el 06 por «Is GTA 6 the Best Game Ever Made?» (🔥 7,3). Pendiente de Adam.
- 20/11 18:55 · Preproducción continua: opinión de Adam sobre el 12 (👎 "más escenas reales del juego y que no sea todo tan resumido"). Short 12 rehecho con 10 de 17 escenas en clip (examen 9,5) y nueva vista previa. Regla nueva en el manual y aviso en el examen: al menos la mitad de las escenas en vídeo; datos explicados, no en una línea. Pendiente de Adam: ¿Shorts de 40-45 s?
- 20/11 21:53 · Preproducción continua: cola llena (06, 07, 09, 10). Visuales de 06 y 07 rehechos con la regla de Adam (mitad o más en clips oficiales); 09 y 10 ya la cumplían. Sin opiniones nuevas.

## 20/11/2026 — Short 13 entregado: «You Can Steal a FIGHTER JET in GTA 6»
- Encargo de Adam (voz Dylan, Higgsfield; saldo antes 5,35 créditos). 3 datos explicados (dónde, cuándo y cómo entrar, el precio: 5 estrellas), 13 de 18 escenas en clips oficiales (regla de Adam). Examen 9,5 APTO, −14,1 LUFS. Citas literales obtenidas con WebSearch (las webs de BGR/SlashGear no se pueden abrir desde la sesión).
- 21/11 09:53 · Preproducción continua: cola llena (06, 07, 09, 10). Lecciones del manual actualizadas: el 12 (1.100) y el 13 (1.000) son los que más rápido crecen → priorizar series «GTA 6 contra GTA 5» y «secretos del mapa». Sin opiniones nuevas.

## 21/11/2026 — Investigación diaria nº 3
- Referentes: la gran pregunta de @GTASixers_Info pasó de 81 mil a 552 mil (×345); @COLETHEMANGTA6 «5 CRAZY THINGS…» 5,1 M. Nuestros 12 y 13 pasan de 1.000 en horas.
- Ideas nuevas: 37 «GTA 6 Took Away These 5 Things From GTA 5» ✅ (🔥 9,6), 38 «Is GTA 6 Worth $80?» ✅ (reconvierte el 07), 39 coche verde en una villa 🟡, 40 600.000 animaciones 🟡.
- X: sigue circulando el bulo del «parche del 25/11» (❌). Nada oficial nuevo de Rockstar.
- Recomendadas hoy: «GTA 6 Took Away These 5 Things From GTA 5» (🔥 9,6) e «Is GTA 6 the Best Game Ever Made?» (🔥 7,6, reconvierte el 06). La nota 🔥 de Press Both Sticks bajó de 10 a 3,6 (el radar varía según los Shorts del día).
- 21/11 12:53 · Preproducción continua: cola llena (06, 07, 09, 10), sin opiniones nuevas. Propuesta actualizada: cambiar el 07 (🔥 0,4) por «GTA 6 Took Away These 5 Things From GTA 5» (🔥 9,6) y el 06 por «Is GTA 6 the Best Game Ever Made?» (🔥 7,6).
- 21/11 15:53 · Preproducción continua: cola llena, sin opiniones nuevas. Al re-verificar la idea 37 («Took Away These 5 Things») solo 2 de 5 datos tienen segundo medio → pasa a 🟡 y deja de recomendarse; hoy se recomiendan «Is GTA 6 the Best Game Ever Made?» y «5 Things TOO Real».

## 21/11/2026 — Duración de los Shorts según formato (Adam)
- Adam pregunta por qué siempre ~30 s. Nueva regla: trucos 25-35 s; listas de 5, «cómo funciona» y GTA 6 contra GTA 5 40-55 s (95-150 palabras); gran pregunta 35-45 s. Cambiado en manual, procedimiento, CLAUDE.md y examen (rango de palabras y duración según título/Formato).

## 21/11/2026 — Modo show: Shorts con más entretenimiento (Adam: "los veo muy secos")
- `shorts/montaje.py`: modo show por defecto (`"show": true`): efectos de sonido sintetizados propios (whoosh en cortes, golpe en cada dato, pop en palabras clave, ding en pastillas, subida de tensión), zoom de golpe en palabras clave, sacudida de cámara al revelar datos, pausa dramática de la música antes del último dato, microcortes (ninguna foto fija > ~2 s) y palabras clave más grandes. Efectos a 0,35 del volumen para no tapar la voz.
- Manual: sección «Entretenimiento: que no sea seco». Examen: aviso «Guion con personalidad» (you ×3 + giro). Procedimiento: no desactivar el modo show.
- Short 08 rehecho en modo show (examen 9,7) y nueva vista previa en «Listo para subir».
- 21/11 18:53 · Preproducción continua: cola llena. Guiones 06, 09 y 10 reescritos con la regla de entretenimiento (hablan a 'you', giro 'here's the crazy part' / 'wait for it'), mismos datos verificados. Sin opiniones nuevas.
- 21/11 21:53 · Preproducción continua: cola llena (06, 07, 09, 10), ya revisada a las 18:53 (personalidad, bucle, clips). Sin opiniones nuevas: sin cambios.

## 21/11/2026 — Recomendaciones sin repetir (Adam)
- Adam: "no quiero que me pongas siempre los mismos títulos recomendados". Regla nueva en el manual + historial `docs/recomendadas.json` (3 días sin repetir, 2 ideas nuevas al día, los preproducidos no se repiten como "producir hoy").
- 4 ideas nuevas verificadas: 41 coche de Paul Walker (Jalopnik, Insider Gaming, Gfinity), 42 3.790 millones en un día (Take-Two, SEC), 43 modo primera persona escondido (GamingBible, LibertyCity), 44 localizadores amarillo/rojo (NoobFeed, PC Gamer; 🔥 10 en el radar).
- Recomendadas: «Yellow or Red? GTA 6's Car Tracker Trick» y «GTA 6 Hid Paul Walker's Car in a Garage».

## 21/11/2026 — Short 14 entregado: «GTA 6 Hid Paul Walker's Car in a Garage»
- Encargo de Adam (voz Fenrir). Primer Short producido desde cero con modo show + guion con personalidad. 14 de 18 escenas en clips oficiales; el coche no aparece en imágenes oficiales, así que no se dice que ningún coche en pantalla sea ese. Examen 9,7 APTO, −14,2 LUFS.

## 22/11/2026 — TODOS los Shorts de 40 a 60 s (Adam: "estoy harto de máximo 30 s")
- Examen: guion 110-175 palabras (ideal 120-160) y vídeo de 40-60 s para todos los formatos. Manual, procedimiento y CLAUDE.md actualizados.
- Short 14 rehecho: 41 s, 135 palabras con más explicación (sin misión ni dinero, registro en el capítulo 2 en un Pay 'n' Spray, chiste de Toy Story), 25 de 30 escenas en clips. Quitado un clip con un deportivo verde para no dar a entender que es el coche de Paul Walker. Examen 9,7.
- `shorts/montaje.py`: cierra los clips ya usados (con 25 clips se agotaba la memoria).
- Los preproducidos (06, 07, 09, 10) tienen guiones de ~85 palabras: hay que alargarlos a 120-160 antes de producirlos.
- 22/11 · Adam aprueba el Short 14 v2 («esto es otra cosa, así sí»): queda como Short modelo en la tabla de lecciones del manual.

## 22/11/2026 — Short 15 entregado: «GTA 6 Made $3.79 BILLION in One Day»
- Encargo de Adam (voz Dylan, 2,4 créditos; quedan 1,45). 49 s, receta del 14 (modo show, 31/36 escenas en clip, contadores animados $3,790,000,000 y 32,500,000). Fuente primaria: nota de Rockstar/Take-Two (Business Wire, Take-Two IR) + Forbes, Motley Fool, Engadget 2013, Fox 5. Giro: son ventas minoristas, no ingresos de Take-Two. Examen 9,7.
- 22/11 09:53 · Preproducción continua: el 07 (212 GB, 🔥 0,4) pasa a shorts/_archivo/ y entra el 16 «Yellow or Red? GTA 6's Car Tracker Trick» (🔥 10, 140 palabras, 40-60 s). Sin opiniones nuevas.

## 22/11/2026 — Investigación diaria nº 4
- Referentes: la gran pregunta de @GTASixers_Info va por 710 mil (×444). Nuestros 14 y 15 (40-60 s, modo show) superan 1.000 en 6 h.
- Ideas nuevas: 45 «Will We Wait 13 Years for GTA 7?» ✅ (Rockstar a Bloomberg vía VGC, Dexerto, SVG), 46 «How to Make Money in Every Chapter of GTA 6» ✅ (PC Gamer, Insider Gaming, GamerFuzion; 🔥 8,3), 47 mapa gratis 🟡, 48 misterio del monte Chiliad 🟡.
- Recomendadas hoy (nuevas, no repetidas): 45 y 46. X: sigue el bulo del parche del 25/11 (❌).
- 22/11 12:53 · Preproducción continua: el 06 se reconvierte en gran pregunta «Is GTA 6 the Best Game Ever Made?» (🔥 7,6; 134 palabras, 40-60 s) con datos re-comprobados (118/147 notas perfectas, GTA 4 98, GTA 5 97). Pendiente alargar 09 y 10 a 120-160 palabras.

## 22/11/2026 — Vídeos largos (12-20 min)
- Adam pide la opción de vídeos largos y estudiar canales que funcionan. Oficina: «Nuevo vídeo» con selector Short / Vídeo largo (el encargo llega como "Producir vídeo largo — TÍTULO: … / Duración: 12-20 min") y panel «🎬 Vídeos largos» (`estado/largos`).
- `shorts/largos.py`: radar de vídeos largos de GTA 6 (4-20 min) con formato detectado y si se puede hacer sin grabar partidas (✅/🎮).
- 4 ideas largas con datos ya verificados: récords de GTA 6, 25 consejos, mapa contra Florida real, secretos de la primera semana.
- `docs/produccion-largo.md`. Pendiente: plantilla horizontal `shorts/montaje_largo.py` (con el primer encargo).
- 22/11 · Oficina: al elegir «Vídeo largo» las ideas de debajo del título cambian a ideas de vídeo largo (con duración); con «Short», vuelven las de Short. 79/79 pruebas.

## 22/11/2026 — PROMPT MAESTRO de vídeos largos (Adam)
- Guardado literal en `docs/prompt-largos.md` con el flujo del equipo, los límites reales (análisis por fotogramas si Adam adjunta el archivo; con solo un enlace no se descarga el vídeo de otro canal) y el prompt de miniatura para ChatGPT. Referenciado en CLAUDE.md y `docs/produccion-largo.md`.
- Oficina: el prompt completo se ve en el panel 🎬 Vídeos largos; campo «Vídeo de referencia (opcional)» al elegir Vídeo largo (el encargo dice "Referencia: <url>" o "que la busque el equipo"). 80/80 pruebas.

## 22/11/2026 — Vídeo largo 01 (FASE 1)
- Encargo «Every Secret Players Found in GTA 6's First Week» (referencia buscada por el equipo). Referencia: @T5G2 «30 Secrets & Easter Eggs In GTA 6!». YouTube bloquea ver la página (anti-robots) y las miniaturas: FASE 1 hecha solo con metadatos, dicho claramente. Guía de estilo propia en largos/01-secretos-semana/fase1-estilo.md. Faltan 10-20 secretos verificados. Esperando a Adam.
- 22/11 14:53 · Preproducción continua: 09 (137 palabras) y 10 (148 palabras, +3 datos verificados) alargados a 40-60 s; versiones anteriores en voz_v1.txt. Los 4 preproducidos (06, 09, 10, 16) ya cumplen 40-60 s.
- 22/11 · Largo 01: gancho rehecho a petición de Adam (16 s en vez de 36, voz más rápida, cortes de ~1 s con golpe de zoom y destello, textos grandes, título «18 SECRETS» de golpe, música más fuerte y efectos). Nuevas capas en montaje_largo.py: grande, titulo, golpe, flash, sfx y música del gancho. Vídeo: 12:03.
- 22/11 17:53 · Preproducción continua: 06 re-comprobado (sigue en 99; «at launch» para el 118/147 porque las críticas han subido). Sin opiniones nuevas; 4 preproducidos en 40-60 s.
- 22/11 20:53 · Preproducción continua: repaso de los 4 preproducidos, sin cambios (sin opiniones nuevas).
- 22/11 23:06 · Short 16 producido (encargo i22jjposbqdvz89d9lho): gancho «Yellow or red?», voz Fenrir 48 s, 19/30 escenas en clips, examen APTO 9,8. En «Listo para subir» con vista previa.
- 23/11 08:53 · Preproducción continua: el 16 ya está producido → entra el 17 «In GTA 6, a Dog on a Jet Ski Can Save You» (Cool Dog, formato secreto, 150 palabras, 3 datos con 2+ medios).
- 23/11 09:23 · Investigación diaria: 5 ideas nuevas (49-53: Pie Grande, el hombre que sabe que está en un videojuego, el ovni, billetes de Red Dead, «The Leonida» en RDR2). Recomendadas: billetes de Red Dead (🔥 7,8) y cómo funciona el dinero (🔥 7,8). Largo nuevo: GTA 6 vs GTA 5, 25 cosas. Out_Now de Rockstar añadido al catálogo (mismo metraje que Pre-Load). Bulo: GTA 6 en Steam/PC. Short 09: solo colores rojo y verde.
- 23/11 11:53 · Preproducción continua: 4 preproducidos (06, 09, 10, 17), todos con 🔥 ≥ 3; sin cambios.
- 23/11 14:53 · Preproducción continua: sin cambios (4 preproducidos, sin opiniones nuevas).
- 23/11 17:53 · Preproducción continua: sin cambios.
- 23/11 20:53 · Preproducción continua: sin cambios.
- 23/11 22:30 · Short 18 producido (encargo g5vhd0um56b0gxfzu28z): «Red Dead 2 Hid GTA 6's Secret in 2018», 52 s, APTO 9,7. Voz pedida Dylan pero Higgsfield sin saldo (1,45 de 2,55): Fenrir.
- 24/11 08:53 · Preproducción continua: 4 preproducidos (🔥 ≥ 3), sin sustituciones. Idea 28 marcada como candidata a «GTA 6 Car Tricks #2» por el éxito del 16.
- 24/11 09:24 · Investigación diaria: 5 ideas nuevas (54-58: Car Tricks #3 quién compra tu coche, WAINK, fin del puente de un botón, Perfil Criminal, barco de Michael). Recomendadas: barco de Michael (🔥 9,8) y Car Tricks #3 (🔥 9,7). Largo nuevo: todo sobre robar coches. Bulo: GTA 6 en Steam/PC.
- 24/11 11:53 · Preproducción continua: sin cambios (09 con 🔥 3,1, en el límite).
- 24/11 14:53 · Preproducción continua: sin cambios.
- 24/11 17:53 · Preproducción continua: sin cambios.
- 24/11 20:38 · Short 17 producido (encargo ryyq1oqi1wrqhpziiyc3): Cool Dog, gancho «A dog can save your life in GTA 6. Seriously.», 43 s, Fenrir, APTO 9,8.
- 24/11 20:53 · Preproducción continua: el 17 ya está producido → entra el 19 «GTA 6 Car Tricks #2: Check THIS App Before Stealing a Car» (WAINK, serie de coches tras el 16; 159 palabras; 3 datos con 2+ medios).
- 24/11 · FORMATO NUEVO «historia con giro» (Adam: basta de Fact 1/2/3): manual, CLAUDE.md y produccion-short.md actualizados; capa «golpe» en montaje.py; el examen suspende si hay «Fact one…» o tarjetas FACT. Guiones de 06, 09, 10 y 19 reescritos (versión anterior en voz_factN.txt).
- 24/11 · Formato «historia con giro» aplicado al equipo y a las recomendaciones: fichas del equipo en la oficina (sin 25-35 s ni FACT n/3), agenda, 19 ideas de investigación y virales con gancho + giro final, y las tareas automáticas de investigación y preproducción con la regla.
- 24/11 21:33 · Short 19 producido (encargo 4g0k9ltiwf75kh9025h1): Car Tricks #2 (WAINK), PRIMERO en formato historia con giro (gancho «Stop. Never steal a car in GTA 6 without this app.», 6 golpes, giro «CHEAP CAR WINS»), 50 s, APTO 9,5. Examen: el gancho de contenido mira la 2.ª frase si la 1.ª es una interjección.
- 25/11 08:53 · Preproducción continua: el 19 ya está producido (y se disparó: +814) → entra el 20 «GTA 6 Car Tricks #3: You Can't Buy Cars. Here's the Trick» (historia con giro, 134 palabras, giro: el primer registro es gratis).
- 25/11 09:24 · Investigación diaria (historia con giro): 4 ideas nuevas (59 límite del banco, 60 los peces no se quedan, 61 Car Tricks #5 superdeportivos, 62 primer parche 🟡). Car Tricks renumerada: #3 = Short 20, #4 = quién compra tu coche (54), #5 = superdeportivos (61). Recomendadas: límite del banco (🔥 8,5) y Pie Grande (🔥 7,3). Largo nuevo: 15 errores de las primeras horas. Bulos: PC 2028 y GTA 6 en Steam.
- 25/11 11:54 · Preproducción continua: sin cambios (4 preproducidos en historia con giro).
- 25/11 14:54 · Preproducción continua: sin cambios.
- 25/11 17:53 · Preproducción continua: sin cambios.
- 25/11 20:53 · Preproducción continua: sin cambios.
- 25/11 21:35 · Encargo zcowwp2j5pgmf2hyh8hu: Short 21 «GTA 6 Money Tricks: Your Bank Has a Limit» producido (Fenrir, 47,8 s, historia con giro, 6 golpes con giro «NEVER COMES OUT», APTO 9,5/10, −14,2 LUFS). En «Listo para subir». Idea 59 → 🎬.
- 25/11 21:48 · Encargo e5apzr83yic46v16yf41: Short 22 «GTA 6 Car Tricks #4: Who Buys Your Stolen Car?» producido (Fenrir, 50,6 s, historia con giro, giro «RANDY», APTO 9,8/10, −14,2 LUFS). En «Listo para subir». Idea 54 → 🎬.
- 26/11 08:53 · Preproducción continua: 4 preproducidos (ninguno con 🔥 < 3, sin sustituciones). Short 20 (Car Tricks #3) enlazado al #4 y aviso: confirmar si Moses registra coches antes de producirlo.
- 26/11 09:23 · Investigación diaria: 4 ideas nuevas (63 ¿casa en GTA 6?, 64 Money Tricks #2 billetes marcados, 65 atracar casi cualquier tienda, 66 armas raras en Ammu-Nation 🟡). Recomendadas: Car Tricks #5 (🔥 8,9) y Money Tricks #2 (🔥 6,6). Largo nuevo: todas las formas de ganar dinero, ordenadas. Referentes: el formato «Gran pregunta» explota (×91). X: sin publicaciones nuevas recogidas.
- 26/11 11:53 · Preproducción continua: 09 «Press Both Sticks» (🔥 1,0) → shorts/_archivo/; preparado el Short 23 «GTA 6 Car Tricks #5: Don't Steal Supercars (Yet)» (🔥 8,9, 140 palabras, giro: el coche puede avisar a la policía si vas despacio).
- 26/11 14:53 · Preproducción continua: sin cambios (4 preproducidos, ninguno con 🔥 < 3).
- 26/11 17:53 · Preproducción continua: sin cambios (4 preproducidos).
- 27/11 05:48 · Repaso del canal: 16.169 (+100), 7 suscriptores. (La preproducción de las 20:53 y el repaso de las 23:48 llegaron con retraso tras un reinicio: preproducción sin cambios, repaso sustituido por este.)
- 27/11 08:53 · Preproducción continua: sin cambios (4 preproducidos, notas 🔥 sin cambios desde ayer).
- 27/11 09:23 · Investigación diaria: 4 ideas nuevas (67 la policía recuerda tu ropa, 68 sin testigos no hay delito, 69 más de 170 animales, 70 seis estrellas 🟡). Recomendadas: Car Tricks #3 (Short 20, 🔥 9,8) y «GTA 6 Cops Remember Your Outfit». Largo nuevo: cómo funciona la policía. X: sin publicaciones nuevas.
- 27/11 11:53 · Preproducción continua: resuelto el aviso del Short 20 (Car Tricks #3): Moses registra coches sin localizador en el capítulo 2 y Pay 'n' Spray los de localizador estándar desde el 3 (games.gg, KeenGamer, NoobFeed). Listo para producir.
- 27/11 · Referente de Adam: @RomainDotLive «What happens if LUCIA eats 100 TACOS in GTA 6?» (6,2 M, ×25,5, 26 s). Formato «¿Qué pasa si…?».
- 27/11 · Referentes de Adam: @Wasted.clips67 «If she asks for help... RUN.» (×353) y @FAZZGTA «How to Make JASON STRONGER» (×51). Ideas nuevas 71 (Jason más fuerte gratis) y 72 (¿qué pasa si mueres con 100.000 0).
- 27/11 · Referentes de Adam: @mispap1 «Jason is one cold mf» (×32, 3,6 M) y @goliatgam «¿Sabías que hay POLICÍAS CORRUPTOS?» (×106; dato sin verificar, no usar).
- 27/11 · Referentes de Adam: @BenGun «This is why GTA 6 sold 45 million copies 😂» (×246) y @prajakoko «Let Him Cook 🔥 Jason Statham ✅» (×6,5). Patrón: título-meme corto con emoji.
- 27/11 · Adam crea 8 puestos nuevos (departamento 07 Crecimiento): Ford, La Bestia, Flash, Mario, Berlín, Sherlock, Paquita y Phileas. Oficina v27 (20 personas, 80/80). Ford en marcha: fábrica automática de 2 Shorts al día (docs/fabrica.md).
- 27/11 · Cursos del departamento 07 (docs/cursos-crecimiento.md). La Bestia entrenada: shorts/titulos.py con 146 títulos de 10 canales (acierto 61 % frente a 50 % del azar); examen.py la evalúa; títulos nuevos en los Shorts 20, 23 y 10. Ford usa La Bestia, Flash (⚡), Berlín, Paquita y Phileas. Oficina v28.
- 27/11 14:17 · Fábrica (Ford), primer turno: Short 10 «What Happens If Jason Throws an Egg Off a Tower? 🥚» (La Bestia 10/10; Fenrir, 52,4 s, APTO 9,8/10, −14,0 LUFS). Serie nueva What Happens If #1. examen.py: «smash» ya no salta con «smashes».
- 27/11 14:53 · Preproducción continua: preparado el Short 24 «What Happens If Jason Stops Training in GTA 6? 💪» (idea 71, La Bestia 10/10, 140 palabras). Quedan 4 preproducidos (06, 20, 23, 24).
- 27/11 17:53 · Preproducción continua: sin cambios (4 preproducidos: 06, 20, 23, 24).
- 27/11 20:17 · Fábrica (Ford), segundo turno: Short 20 «Where Does Jason Buy Cars in GTA 6? 🚗» (Car Tricks #3, La Bestia 9,4; Fenrir, 48,6 s, APTO 9,8/10, −14,2 LUFS). Cola: 08, 10 y 20 por subir.
- 27/11 20:53 · Preproducción continua: preparado el Short 25 «What Happens If Jason Robs a Bank in GTA 6? 💸» (Money Tricks #2, idea 64, La Bestia 10/10). Preproducidos: 06, 23, 24, 25.
- 28/11 08:53 · Preproducción continua: sin cambios (4 preproducidos: 06, 23, 24, 25).
- 28/11 09:23 · Investigación diaria: 4 ideas nuevas (73 truco que bloquea el guardado, 74 volcar el coche, 75 Lucia contra Jason 🟡, 76 coche destrozado 🟡). Recomendadas: «What Happens If Jason Flips His Car» (🔥 9,2) y «Michael's Boat» (🔥 10). Largo nuevo: «Everything GTA 6 Never Tells You». X: sin publicaciones nuevas.
- 28/11 11:53 · Preproducción continua: sin cambios (4 preproducidos: 06, 23, 24, 25).
- 28/11 14:17 · Fábrica (Ford): Short 24 «What Happens If Jason Stops Training in GTA 6? 💪» (What Happens If #2, La Bestia 10/10; Fenrir, 50,3 s, APTO 10/10, −14,2 LUFS). Gancho acortado a «What if Jason stops training?» para cumplir los 3 s.
- 28/11 14:53 · Preproducción continua: preparado el Short 26 «What Happens If Jason Uses a Cheat in GTA 6? 💀» (idea 73, La Bestia 10/10, What Happens If #3). Preproducidos: 06, 23, 25, 26.
- 28/11 17:53 · Preproducción continua: sin cambios (4 preproducidos: 06, 23, 25, 26).
- 28/11 20:17 · Fábrica (Ford): Short 23 «What Happens If Jason Drives Slow in a Stolen Supercar? 🚔» (Car Tricks #5, La Bestia 10/10; Fenrir, 48,5 s, APTO 9,8/10, −14,1 LUFS). Cola: 08, 23 y 24.
- 28/11 20:53 · Preproducción continua: preparado el Short 27 «What Happens If Jason Flips His Car in GTA 6? 🚗» (idea 74, La Bestia 10/10; Scooter Bros con 3 fuentes). Preproducidos: 06, 25, 26, 27.
- 29/11 08:53 · Preproducción continua: sin cambios (4 preproducidos: 06, 25, 26, 27).
- 29/11 09:23 · Investigación diaria: 4 ideas nuevas (77 psicópata y perfil permanente, 78 huracán, 79 apps del móvil, 80 caimán 🟡). Recomendadas: huracán (🔥 8,9) y psicópata (🔥 7,7). Largo nuevo: el Perfil Criminal explicado. X: sin publicaciones nuevas.
- 29/11 11:53 · Preproducción continua: sin cambios (4 preproducidos: 06, 25, 26, 27).
- 29/11 14:17 · Fábrica (Ford): Short 25 «What Happens If Jason Robs a Bank in GTA 6? 💸» (Money Tricks #2, La Bestia 10/10; Fenrir, 49,3 s, APTO 10/10, −14,1 LUFS). examen.py: ahora cuenta fuentes con dominios .gg, .how, .io… Cola: 08, 24 y 25.
- 29/11 14:53 · Preproducción continua: preparado el Short 28 «What Happens If Jason Becomes a Psycho in GTA 6? 💀» (idea 77, La Bestia 10/10). Preproducidos: 06, 26, 27, 28.
- 29/11 17:53 · Preproducción continua: sin cambios (4 preproducidos: 06, 26, 27, 28).
- 29/11 19:17 · Fábrica (Ford): Short 27 «What Happens If Jason Flips His Car in GTA 6? 🚗» (La Bestia 10/10), 47,3 s, Fenrir, examen APTO 10/10, −14 LUFS. Preproducido 27 → producido; cola: 08, 24, 25, 27.
- 29/11 20:53 · Preproducción continua: nuevo Short 29 «What Happens If Jason Posts a Selfie in GTA 6? 📱» (idea 79, 🔥 10, La Bestia 10/10); Snapmatic sin publicar confirmado por Beebom, Insider Gaming y GTA Intel. Preproducidos: 06, 26, 28, 29.
- 30/11 08:53 · Preproducción continua: sin cambios (4 preproducidos: 06, 26, 28, 29; ninguno con 🔥 < 3).
- 30/11 09:23 · Investigación diaria: ideas 81-85 (sin blanca, Key Cloner = Car Tricks #6, cajas fuertes, almacén de Hamlet y largo «robar coches»). Recomendadas: «What Happens If Jason Is Too Broke» y «This GTA 6 Character Knows He's in a Video Game». En X: bulo de los clones y PC con archivos filtrados (evitar); huevos de pascua con mejoras de estadísticas y portal sin confirmar (🟡).
- 30/11 11:53 · Preproducción continua: sin cambios (4 preproducidos: 06, 26, 28, 29; 🔥 entre 6,9 y 8,7).
- 30/11 13:21 · Fábrica (Ford): cola llena (08, 24, 25, 27 sin subir); no produce.
- 30/11 14:53 · Preproducción continua: sin cambios (4 preproducidos).
- 30/11 17:53 · Preproducción continua: sin cambios (4 preproducidos).
- 30/11 19:18 · Fábrica (Ford): cola llena; no produce.
- 30/11 20:53 · Preproducción continua: sin cambios (4 preproducidos).
- 01/12 · YouTube: el equipo ya sube los vídeos con la API oficial (permiso OAuth de Adam, sin contraseña). Subidos y programados: Short 27 (mié 2/12 00:30), 25 (jue 3/12 00:30), largo 02 (jue 3/12 18:00), 24 (vie 4/12 00:30) y 08 (sáb 5/12 00:30), hora de Madrid. Herramienta shorts/subir_youtube.py, guía docs/subir-youtube.md, registro docs/subidas.json. Credenciales solo en el contenedor.
- 01/12 · Regla de Adam: los vídeos largos se suben en privado SIN programar (borrador) para que Adam ponga la miniatura. Largo 02 desprogramado.
- 01/12 08:53 · Preproducción continua: sin cambios (4 preproducidos).
- 01/12 09:24 · Investigación diaria: ideas 86-90 (primera persona quitada por el parche del 30/11, lo que viene después de GTA 6, bulo del PC en Navidad, cámaras acorazadas y largo «todos los golpes a bancos»). Recomendadas: «What Happens After GTA 6?» y «What Happens If Jason Plays in First Person?». Bulos en X: PC el 25/12, retraso al 17/12, PC pirata.
- 01/12 · Calendario automático (Adam): L-M-J-V-S 2 Shorts (00:30 y 18:30), X y D 1 largo (18:00). Nuevo shorts/calendario.py; subir_youtube.py programa al subir, reprograma y renueva el permiso (permiso). Ford rellena el siguiente hueco y sube solo. Shorts ya subidos recolocados: 27 mar 1/12 18:30, 25 jue 00:30, 24 jue 18:30, 08 vie 00:30.
- 01/12 · Adam: los largos se quedan en borrador (él pone la miniatura y publica a las 18:00). El largo 02 ocupa el hueco del miércoles 2/12.
- 01/12 · Adam: el largo nunca se publica ni se programa (queda en borradores de YouTube) y el prompt de miniatura se le pega en el chat. Ford actualizado.
- 01/12 · Oficina v29: panel nuevo «📅 Calendario de publicación» (estado/calendario, lo genera shorts/calendario.py oficina) y «Listo para subir» explica que el equipo sube solo. Agenda del equipo actualizada con el trabajo real del calendario. 80/80 pruebas.
- 01/12 11:53 · Preproducción continua: sin cambios (4 preproducidos).
- 01/12 13:19 · Fábrica (Ford): calendario cubierto 72 h; no produce (siguiente hueco: vie 4/12 18:30).
- 01/12 14:53 · Preproducción continua: sin cambios (4 preproducidos).
- 01/12 18:45 · ✅ El Short 27 se publicó solo a las 18:30 con la programación de la API (público). Calendario de la oficina actualizado.
- 01/12 17:53 · Preproducción continua: sin cambios (4 preproducidos).
- 01/12 19:18 · Fábrica (Ford): Short 26 «What Happens If Jason Uses a Cheat in GTA 6? 💀» (10/10), 48,6 s, APTO 9,8, −14 LUFS. Subido y programado: vie 4/12 18:30 (https://youtu.be/XEZNX_R8VJU).
- 01/12 20:53 · Preproducción continua: nuevo Short 30 «What Happens If Jason Steals a Car Without Keys? 🔑» (Car Tricks #6, idea 82, La Bestia 10/10). Preproducidos: 06, 28, 29, 30.
- 02/12 08:53 · Preproducción continua: sin cambios (4 preproducidos: 06, 28, 29, 30).
- 02/12 09:24 · Investigación diaria: ideas 91-94 (mapa con zonas guardadas, menú escondido del coche = Car Tricks #7, rumor PC 2027, largo «el futuro de GTA 6») y la idea 86 con un segundo giro (nuevo truco de primera persona). Recomendadas: «Why Did Rockstar Leave Part of Jason's Map Empty?» y «What Happens If Jason Opens His Car Menu?». Bulos: PC el 25/12, retraso al 17/12.
- 02/12 11:53 · Preproducción continua: sin cambios (4 preproducidos).
- 02/12 13:18 · Fábrica (Ford): Short 30 «What Happens If Jason Steals a Car Without Keys? 🔑» (Car Tricks #6, 10/10), 50,1 s, APTO 10/10, −14 LUFS. Programado sáb 5/12 00:30 (https://youtu.be/DreXLaa9P8s). Arreglo: la flecha «→» no existe en la fuente de las pastillas; usar «:».
- 02/12 14:53 · Preproducción continua: nuevo Short 31 «What Happens If Jason Robs a Vault in GTA 6? 🏦» (Money Tricks #3, idea 89, La Bestia 10/10). Preproducidos: 06, 28, 29, 31.
- 02/12 17:53 · Preproducción continua: sin cambios (4 preproducidos: 06, 28, 29, 31).
- 02/12 19:18 · Fábrica (Ford): Short 29 «What Happens If Jason Posts a Selfie in GTA 6? 📱» (10/10), 49,7 s, APTO 9,8, −14 LUFS. Programado sáb 5/12 18:30 (https://youtu.be/-pSy4xh4g0M).
- 02/12 20:53 · Preproducción continua: nuevo Short 32 «What Happens If Jason Flies Into a Hurricane in GTA 6? 🌀» (idea 78, La Bestia 10/10, What Happens If #7). Preproducidos: 06, 28, 31, 32.
- 04/12 · Ford: largo 03 «10 Things GTA 6 Never Tells You About Stealing Cars 🚗» (2.154 palabras, Fenrir, 12:41, 1080p, −14 LUFS) en `largos/03-robar-coches/`. Subido en privado SIN programar (https://youtu.be/Aa6n_RUuR20) para el hueco del dom 06/12 18:00; Adam pone la miniatura (`miniatura-prompt.md`) y publica. Repaso del canal 04/12: 22.217 visualizaciones (+1.347); Shorts 25, 24 y 08 publicados solos.
- 04/12 08:53 · Preproducción: 4 Shorts preproducidos (06, 28, 31, 32) repasados, sin cambios. Agenda de la oficina actualizada.
- 04/12 09:23 · Investigación diaria: ideas 95-99 (radio secreta con WAINK 🔥9,3, Car Tricks #7 derrapar 🔥8,8, Game Awards Players' Voice, camioneta de policía 🟡, largo «Every App on Jason's Phone»). Bulos en X: PC el 25/12 y «sin PC» (❌). Oficina: virales, investigación, tendencias, largos y referentes.
- 04/12 11:53 · Preproducción: sin cambios (4 preproducidos, ninguno con 🔥 < 3).
- 04/12 14:17 · Ford: Short 31 «What Happens If Jason Robs a Vault in GTA 6? 🏦» (Fenrir, 47,7 s, examen 9,8 APTO, −14 LUFS) subido y programado para el lun 07/12 00:30 (https://youtu.be/xlgrUSXzj4M).
- 04/12 14:53 · Preproducción: Short 33 «This GTA 6 Character Knows He's in a Video Game 🛸» (idea 50, 🔥 8,4) preparado en shorts/33-sabe-videojuego (147 palabras, historia con giro). Vuelven a ser 4 preproducidos.
- 04/12 17:53 · Preproducción: sin cambios (4 preproducidos: 06, 28, 32, 33).
- 04/12 19:40 · Fábrica (Ford): Short 33 «What Happens If Jason Opens This Garage in GTA 6? 🛸» (La Bestia 10.0) producido: 44,9 s, examen 9,5 APTO, −14,1 LUFS. Subido https://youtu.be/evQ4MV9Rt_A programado lun 07/12 18:30. Quedan preproducidos 06, 28 y 32.
- 04/12 20:55 · Preproducción: Short 34 «What Happens After GTA 6? Rockstar Already Answered ⏱️» (idea 87, 🔥 9,9) preparado en shorts/34-despues-gta6 (149 palabras, historia con giro; fuentes VGC y Kotaku). Preproducidos: 06, 28, 32, 34.
- 05/12 08:54 · Preproducción: 4 preproducidos (06, 28, 32, 34); repaso sin cambios (Metacritic de GTA 6 sigue en 99; ninguno usa «Fact one»).
- 05/12 09:27 · Investigación diaria: ideas 100-105 (portal a Vice City ✅, bloque de Mario ✅, guantes 🟡, cangrejo gigante 🟡, pitón del pantano 🟡, LARGO secretos de Vice City ✅). Recomendadas: Portal (🔥 9,6) y Block (🔥 10). Bulos en X: PC 25/12 y descalificación en The Game Awards.
- 05/12 11:53 · Preproducción: sin cambios (4 preproducidos, todos con 🔥 alto).
- 05/12 13:28 · Fábrica (Ford): Short 34 «What Happens If Rockstar Skips the 13-Year Wait? ⏱️» (La Bestia 7.7) producido: 42,6 s, examen 9,5 APTO, −14,1 LUFS. Subido https://youtu.be/UmGxPx3E7CU programado mar 08/12 00:30. Quedan preproducidos 06, 28 y 32.
- 05/12 14:54 · Preproducción: Short 35 «What Happens If Jason Plays in First Person? 👀» (idea 86, 🔥 9,3) preparado en shorts/35-primera-persona (144 palabras; Kotaku, PC Games, Yahoo Tech). Preproducidos: 06, 28, 32, 35.
- 05/12 17:53 · Preproducción: sin cambios (4 preproducidos: 06, 28, 32, 35).
- 05/12 19:29 · Fábrica (Ford): Short 32 «What Happens If Jason Flies Into a Hurricane in GTA 6? 🌀» (La Bestia 10.0) producido: 47,7 s, examen 9,5 APTO, −14,2 LUFS; fuentes con URL y cita de Owen Shepherd. Subido https://youtu.be/4q6KJCMZjrA programado mar 08/12 18:30. Quedan preproducidos 06, 28 y 35.
- 05/12 20:54 · Preproducción: Short 36 «What Happens If Jason Is Too Broke in GTA 6? 💸» (idea 81, 🔥 8,2) preparado en shorts/36-sin-blanca (131 palabras; GamesRadar+, Notebookcheck, cita de Rob Nelson). Preproducidos: 06, 28, 35, 36.
- 06/12 08:53 · Preproducción: sin cambios (4 preproducidos: 06, 28, 35, 36).
- 06/12 09:26 · Investigación diaria: ideas 106-111 (revistas de estilo con WAiNK ✅ —serie del móvil tras disparo del Short 29—, radio de fiestas ✅, música de GTA 6 en The Game Awards ✅, pestaña Explorar 🟡, casa navideña 🟡, LARGO desbloqueos ocultos ✅). Recomendadas: Magazine (🔥 8,9) y Radio (🔥 8,9). Bulo en X: descalificación en TGA.
- 06/12 11:55 · Preproducción: ya hay 4 preproducidos (06, 28, 35, 36); repaso del Short 06 (sigue 99, empatado con Ocarina; «primero» solo con 1 fuente, no se usa). Sin Shorts nuevos.
- 06/12 14:55 · Preproducción: 4 preproducidos; bucle final del Short 28 pulido (enlaza con el gancho). Sin Shorts nuevos.
- 06/12 17:54 · Preproducción: 4 preproducidos repasados (frases ≤ 22 palabras, sin «Fact one»); sin cambios.
- 06/12 20:00 · Fábrica (Ford): largo 04 «Jason's Phone Is the Most Dangerous Thing in GTA 6» (idea 99, 11:52, −14,0 LUFS, voz Fenrir) subido en privado sin fecha: https://youtu.be/kmB7956y9vQ. Adam pone la miniatura y lo publica el miércoles 09/12 a las 18:00. Subtítulos: la API devolvió 403 (subir subtitulos.srt a mano).
- 06/12 20:54 · Preproducción: 4 preproducidos, sin cambios.
- 07/12 08:55 · Preproducción: 4 preproducidos; Short 35 re-comprobado (el truco del garaje sigue sin parche).
- 07/12 09:40 · Investigación diaria: ideas 112-117 (Christine, el coche poseído ✅; coche de Dom ✅; búnker del presidente con tanque ✅; abandono por capítulos 🟡; búnker de Frampton 🟡; LARGO todos los easter eggs ✅). Recomendadas: coche de Dom (🔥 9,8) y búnker (🔥 9,1). Bulos en X: GTA 6 en PC el 25/12 y retraso al 17/12.
- 07/12 11:54 · Preproducción: 4 preproducidos, sin cambios.
- 07/12 14:26 · Fábrica (Ford): Short 06 «Is GTA 6 the Best Game Ever Made? 🏆» (43 s, −14,1 LUFS, examen 9,7/10 APTO, La Bestia 7,1) subido https://youtu.be/hGLdNkh_EgM, programado jueves 10/12 00:30. Oficina: publicar v90 (vista previa), calendario v16, equipo v27.
- 07/12 15:55 · Preproducción: Short 06 ya producido → preparado el Short 37 «What Happens If Jason Opens This Farm Garage in GTA 6? 👻» (idea 112, coche poseído, P05 ESD; La Bestia 10/10). Preproducidos: 28, 35, 36, 37.
- 07/12 18:53 · Preproducción: 4 preproducidos (28, 35, 36, 37), sin cambios.
- 07/12 20:40 · Fábrica (Ford): Short 36 «What Happens If Jason Is Too Broke in GTA 6? 💸» (41,7 s, −14,2 LUFS, examen 9,8/10 APTO, La Bestia 10/10) subido https://youtu.be/-GBfayu7CZs, programado jueves 10/12 18:30. Voz rehecha más rápida para que el gancho dure ≤ 3 s. Preproducidos: 28, 35, 37.
- 07/12 21:55 · Preproducción: Short 36 ya producido → preparado el Short 38 «GTA 6 Car Tricks #7: How to Drift Like a Pro 🚗» (idea 96, 🔥 9,2). Citas literales pendientes de comprobar al producir (la red bloquea las guías). Preproducidos: 28, 35, 37, 38.
- 08/12 08:55 · Preproducción: 4 preproducidos (28, 35, 37, 38); el truco del Short 35 sigue sin parche.
- 08/12 09:47 · Investigación diaria: ideas 118-122 (alienígena que te hace más fuerte ✅; peleas con peatones que escalan ✅; GTA 6 sin anuncios reales ✅; secreto zombi de Undead Nightmare 🟡; LARGO todas las mejoras permanentes ✅). Recomendadas: la pelea (🔥 8,9) y el alienígena (🔥 7,2). X: GTA VI en la final del Players' Voice (votar hasta el 9/12); «Online confirmado» sin fuente oficial.
- 08/12 11:53 · Preproducción: 4 preproducidos (28, 35, 37, 38) con 🔥 alto, sin cambios. Permiso de YouTube caducado: código enviado a Adam.
- 08/12 13:35 · Fábrica (Ford): Short 37 «What Happens If Jason Opens This Farm Garage in GTA 6? 👻» (49,2 s, −14,0 LUFS, examen 9,5/10 APTO, La Bestia 10/10) listo para el viernes 11/12 00:30. Pendiente de subir: el permiso de YouTube caducó (código nuevo enviado a Adam). Pausa de 1,4 s recortada en la matrícula.
- 08/12 13:50 · Permiso de YouTube: el código LWG-JFT-BTVY caducó sin aprobar. Short 37 sigue pendiente de subir (viernes 11/12 00:30).
- 08/12 14:55 · Preproducción: Short 37 ya producido → preparado el Short 39 «What Happens If Brands Try to Get Into GTA 6? 📺» (idea 120; La Bestia 8,6). Preproducidos: 28, 35, 38, 39.
- 08/12 17:53 · Preproducción: 4 preproducidos (28, 35, 38, 39), sin cambios.
- 08/12 19:30 · Fábrica (Ford): Short 35 «What Happens If Jason Plays GTA 6 in First Person? 👀» (48,4 s, −14,1 LUFS, examen 9,5/10 APTO, La Bestia 10/10) listo para el viernes 11/12 18:30. Gancho acortado («…plays in first person?») para que dure ≤ 3 s. Pendientes de subir: 37 y 35 (permiso de YouTube, código XCM-ZFC-SQZJ enviado).
- 08/12 21:15 · Preproducción: Short 40 «What Happens If Jason Opens This Portal in GTA 6? 🌀» (idea 100, 🔥 9,3; La Bestia 10). Datos en 6 medios; la moto y el color de la camisa no coinciden y se dejan fuera. Citas literales del cuerpo pendientes porque el proxy bloquea las webs. Lote: 28, 38, 39, 40.
- 09/12 08:53 · Preproducción: lote lleno (28, 38, 39, 40). Ninguno baja de 🔥 3 y ninguno dice «Fact one». Las citas literales del 38 siguen bloqueadas por el proxy. Sin cambios.
- 09/12 09:23 · Investigación diaria: ideas 123-127 (árbol Old Goliath, Car Tricks #9 ajuste de conducción, NPC enfadados, bulo del PC 🟡, largo «Every Hidden Interaction»). Recomendadas hoy: 123 y 124. Bulo en X: GTA 6 en PC el 25/12 (falso).
- 09/12 11:53 · Preproducción: lote lleno (28, 38, 39, 40). Con las notas nuevas, todos superan 🔥 3. Sin cambios. Siguiente cuando haya hueco: Car Tricks #9 (🔥 8,5).
- 09/12 14:53 · Preproducción: lote lleno (28, 38, 39, 40), notas 🔥 sin cambios. Sin cambios.
- 09/12 17:53 · Preproducción: lote lleno (28, 38, 39, 40). Sin cambios.
- 09/12 20:53 · Preproducción: lote lleno (28, 38, 39, 40). Sin cambios.
- 09/12 23:49 · Repaso del canal: YouTube cambió el formato de la página de Shorts (las vistas van en «secondRow»); canal.py lee el formato nuevo. Short 06 publicado. 32.745 visualizaciones, 21 suscriptores.
- 10/12 08:53 · Preproducción: lote lleno (28, 38, 39, 40). Sin cambios.
- 10/12 09:23 · Investigación diaria: ideas 128-132 (¿mapa pequeño?, truco del dinero, Manatees = Dolphins, caja de 399 $, largo «Every Real Place, Team and Brand GTA 6 Parodies»). Recomendadas hoy: 125 (NPC enfadados, 🔥 9,3) y 128. Bulo en X: PC el 25/12; «Rockstar parcheó el truco del dinero» sin confirmar.
- 10/12 11:53 · Preproducción: lote lleno (28, 38, 39, 40), todos con 🔥 de 5 o más. Sin cambios.
- 10/12 · Fábrica (Ford): Short 38 «GTA 6 Car Tricks #7: What Happens If Jason Pulls the Handbrake? 🚗» (La Bestia 10, 48,5 s, −14,0 LUFS, examen 9,5 APTO) para el sábado 12/12 00:30. Pendiente de subir con 37 y 35 (permiso de YouTube, código KVF-RDQ-SNJB).
- 10/12 15:00 · Preproducción: Short 41 «What Happens If Jason Hits This Block in GTA 6? 🍄» (idea 101, La Bestia 10, 136 palabras) en shorts/41-bloque. Lote: 28, 39, 40, 41. Oficina: agenda v39, investigacion v54, actividad.
- 10/12 17:48 · Repaso del canal: 21 suscriptores, 32.811 visualizaciones (+35). Huracán +26; el 36 ya publicado. Oficina: canal v82, publicar v107.
- 10/12 17:53 · Preproducción: lote 4 de 4 (28, 39, 40, 41); formato correcto, nada que sustituir. Oficina: agenda v40, actividad.
- 10/12 19:45 · Fábrica (Ford): Short 40 «What Happens If Jason Opens This Portal in GTA 6? 🌀» producido (51,8 s, −14,1 LUFS, examen 9,5 APTO) para el sábado 12/12 18:30 (2026-12-12T17:30Z). Pastilla «KENT PAUL» cambiada a «MALIBU CLUB» para no ponerla sobre otro personaje. Sin subir: código de YouTube MFB-JFB-FSBD pendiente de aprobar. Oficina: publicar v108, equipo v31, actividad.
- 10/12 20:53 · Preproducción: Short 42 «What Happens If Jason Uses the Money Glitch in GTA 6? 💰» (idea 129, La Bestia 10, 144 palabras). Novedad: tras la actualización del 8/12 los jugadores dicen que el truco ya no funciona (Sirus Gaming, Playday; no oficial) → es el giro. Lote: 28, 39, 41, 42. Oficina: agenda v41, investigacion v55.
- 10/12 23:48 · Repaso del canal: 21 suscriptores, 33.818 visualizaciones (+1.007). El 36 «Too Broke» hace 1.000 en 6 h → propuesta de serie de dinero de Jason. Oficina: canal v83, publicar v109.
- 11/12 05:48 · Repaso del canal: 21 suscriptores, 33.843 visualizaciones (+25). Oficina: canal v84, publicar v110.
- 11/12 08:53 · Preproducción: lote 4 de 4 (28, 39, 41, 42); formato correcto, nada que sustituir. Oficina: agenda v42, actividad.
- 11/12 09:23 · Investigación diaria: 4 ideas nuevas (133 cromos Panini, 134 BAFTA, 135 «Never Commits a Crime», 136 LARGO «Every Way to Get Rich»); 126 (PC) pasa a ✅. Recomendadas hoy: «Never Commits a Crime» (🔥 7,0) y «NFL team» (🔥 6,4). Bulo en X: Rob Nelson «sin online» en The Game Awards (Rockstar no estuvo). Aviso en el Short 35: posible parche del truco del garaje sin confirmar. Oficina: investigacion v56, virales v24, largos v20, referentes v21, tendencias v25.
- 11/12 11:48 · Repaso del canal: 21 suscriptores (YouTube no los mostró; último dato), 33.853 visualizaciones (+10). Oficina: canal v85, publicar v111.
- 11/12 11:53 · Preproducción: lote 4 de 4 (28, 39, 41, 42), nada que sustituir. Short 42: giro reforzado con GTABoom (3 medios dicen que el truco cayó el 8/12). Oficina: agenda v43, actividad.
- 11/12 13:55 · Fábrica (Ford): largo 05 «What Happens If You Compare GTA 6 to Real Florida? 🌴» (idea 132, La Bestia 8,6; 1.922 palabras, 12:28, −14,0 LUFS, voz Fenrir 0,75) producido para el domingo 13/12 18:00. Flechas «→» cambiadas por «=» (la fuente no tiene ese glifo). SIN SUBIR: el código GYB-FJK-YJZQ caducó sin aprobar. Oficina: largos v21, actividad.
- 11/12 14:53 · Preproducción: lote 4 de 4 (28, 39, 41, 42), sin cambios. Oficina: agenda v44, actividad.
- 11/12 17:48 · Repaso del canal: 21 suscriptores, 33.868 visualizaciones (+15). Oficina: canal v86, publicar v112.
- 11/12 17:53 UTC · Preproducción: lote 4/4 (28, 39, 41, 42), notas 🔥 ≥ 5.6, sin cambios. Agenda v45.
- 11/12 19:17 UTC · Ford: hueco sáb 12/12 00:30 ya cubierto (Short 38 producido). Permiso YouTube caducado: código pedido a Adam, esperando para subir 37, 35, 38, 40 y Largo 05.
- 11/12 · Código ZDN-DDK-KWTF caducó sin aprobar. No se pide otro hasta el próximo Ford o hasta que Adam escriba «permiso».
- 11/12 20:53 UTC · Preproducción: lote 4/4 sin cambios. Agenda v46.
- 11/12 23:48 UTC · Canal: 21 subs, 33.883 visualizaciones (+15). canal v87, publicar v113.
- 12/12 05:48 UTC · Canal: 21 subs, 33.896 visualizaciones (+13). canal v88, publicar v114.
- 12/12 08:53 UTC · Preproducción: lote 4/4 sin cambios. Agenda v47.
- 12/12 09:23 UTC · Investigación diaria: ideas 137-141 (Juego del Año con 8 premios, Lucía/Manni L. Perez, coche fantasma Car Tricks #10, 60 M estimados, largo «primer mes»). Recomendadas: Lucía (🔥 10) y Juego del Año (🔥 8,3). Bulo X: PC el 25/12. Short 42: nota 🟡 de maleteros. referentes v22, largos v22, virales v25, investigacion v57, tendencias v26.
- 12/12 11:48 UTC · Canal: 21 subs, 33.896 visualizaciones (+0). canal v89, publicar v115.
- 12/12 11:53 UTC · Preproducción: lote 4/4, notas 🔥 5,6-9,8, sin cambios. Agenda v48.
- 12/12 13:17 UTC · Ford: no hace falta producir; las próximas 72 h ya están cubiertas con los Shorts 40, 38, 37 y 35 (y el Largo 05). Código YouTube SJK-CFG-KPYL pedido a Adam.
- 12/12 · Código SJK-CFG-KPYL caducó sin aprobar. Siguiente intento: próximo Ford o cuando Adam escriba «permiso».
- 12/12 14:53 UTC · Preproducción: lote 4/4 sin cambios. Agenda v49.
- 12/12 17:48 UTC · Canal: 21 subs, 33.896 visualizaciones (+0). canal v90, publicar v116.
- 12/12 17:53 UTC · Preproducción: lote 4/4 sin cambios. Agenda v50.
- 12/12 19:17 UTC · Ford: calendario 72 h cubierto con Shorts producidos (40, 38, 37, 35) y Largo 05. Código YouTube MVQ-TMX-JSYR pedido.
- 12/12 · Código MVQ-TMX-JSYR caducó sin aprobar.
- 12/12 20:53 UTC · Preproducción: lote 4/4 sin cambios. Agenda v51.
- 12/12 23:48 UTC · Canal: 21 subs, 33.896 visualizaciones (+0). canal v91, publicar v117.
- 13/12 05:48 UTC · Canal: 21 subs, 33.896 visualizaciones (+0). canal v92, publicar v118.
- 13/12 08:53 UTC · Preproducción: lote 4/4 sin cambios. Agenda v52.
- 13/12 09:23 UTC · Investigación diaria: ideas 142-145 (voz en la radio, Platypus IV, archivo en la BnF, largo «misterios sin resolver»). Corregida la idea 140: el actor de Jason es Dylan Rourke (público desde el 19/11). Recomendadas: barco (🔥 7,8) y canción (🔥 7,3). Bulos X: PC el 25/12; rumor de 5 capítulos con Niko en enero. 🟡 bajada de Metacritic a 98 sin confirmar. referentes v23, largos v23, virales v26, investigacion v58, tendencias v27.
- 13/12 11:48 UTC · Canal: 21 subs, 33.896 visualizaciones (+0). canal v93, publicar v119.
- 13/12 11:53 UTC · Preproducción: lote 4/4, notas 🔥 7,4-10, sin cambios. Agenda v53.
- 13/12 13:17 UTC · Ford: hueco de hoy = Largo 05 (producido). Calendario 72 h cubierto. Código YouTube MLS-DKJ-BNCT pedido.
- 13/12 · Código MLS-DKJ-BNCT caducó sin aprobar.
- 13/12 14:53 UTC · Preproducción: lote 4/4 sin cambios. Agenda v54.
- 13/12 17:48 UTC · Canal: 21 subs, 33.896 visualizaciones (+0). canal v94, publicar v120.
- 13/12 17:53 UTC · Preproducción: lote 4/4 sin cambios. Agenda v55.
- 13/12 19:17 UTC · Ford: 72 h cubiertas (Shorts 40, 38, 37, 35 lun-mar; Largo 05 pasa al miércoles 16/12 18:00). Código YouTube SYB-RDT-SQK pedido.
- 13/12 · Código SYB-RDT-SQK caducó sin aprobar.
- 13/12 20:53 UTC · Preproducción: lote 4/4 sin cambios. Agenda v56.
- 13/12 23:48 UTC · Canal: 21 subs, 33.896 visualizaciones (+0). canal v95, publicar v121.
- 14/12 05:48 UTC · Canal: 21 subs, 33.896 visualizaciones (+0). canal v96, publicar v122.
- 14/12 08:53 UTC · Preproducción: lote 4/4 sin cambios. Agenda v57.
- 14/12 09:23 UTC · Investigación diaria: ideas 146-149 (demonio de Capri, contenedor Backrooms, cabaña 7304, largo salas secretas). Recomendadas: demonio + saltar del coche. Bulo X: PC 25/12. Oficina: referentes v24, largos v24, virales v27, investigacion v59, tendencias v28.
- 14/12 11:48 UTC · Repaso canal: 21 subs, 33.897 vistas (+1). Oficina: canal v97, publicar v123.
- 14/12 11:53 UTC · Preproducción: lote 4/4 sin cambios (notas 39=9,1 · 41=8,1 · 28=6,3 · 42=6,1). Agenda v58.
- 14/12 13:17 UTC · Ford: hueco lunes 14/12 18:30 (short). Permiso YouTube caducado (invalid_grant); código NRZT-DLHK enviado a Adam. Listos: 40, 38, 37, 35 + Largo 05.
- 14/12 13:47 UTC · Código NRZT-DLHK caducado sin aprobar; sigue invalid_grant. Hueco 18:30 sin cubrir.
- 14/12 14:53 UTC · Preproducción: lote 4/4 sin cambios. Agenda v59.
- 14/12 17:48 UTC · Repaso canal: 21 subs, 33.897 vistas (+0). Oficina: canal v98, publicar v124.
- 14/12 17:53 UTC · Preproducción: lote 4/4 sin cambios. Agenda v60.
- 14/12 19:17 UTC · Ford: hueco martes 15/12 00:30. invalid_grant; código DGX-LNC-JBRC enviado.
- 14/12 19:47 UTC · Código DGX-LNC-JBRC caducado sin aprobar; sigue invalid_grant.
- 14/12 20:53 UTC · Preproducción: lote 4/4 sin cambios. Agenda v61.
- 14/12 23:48 UTC · Repaso canal: 21 subs, 33.897 vistas (+0). Oficina: canal v99, publicar v125.
- 15/12 05:48 UTC · Repaso canal: 21 subs, 33.897 vistas (+0). Oficina: canal v100, publicar v126.
- 15/12 08:53 UTC · Preproducción: lote 4/4 sin cambios. Agenda v62.
- 15/12 09:23 UTC · Investigación diaria: ideas 150-153 (collar bomba Hyde Island, Car Tricks #11 cajeros, Tenebrae Lux, largo de glitches parcheados). Recomendadas: cajeros + biblioteca. Short 42: giro confirmado (2 medios). Oficina: referentes v25, largos v25, virales v28, investigacion v60, tendencias v29.
- 15/12 11:48 UTC · Repaso canal: 21 subs, 33.897 vistas (+0). Oficina: canal v101, publicar v127.
- 15/12 11:53 UTC · Preproducción: lote 4/4 sin cambios (41=6,6 · 42=6,3 · 28=5,8 · 39=4,4). Agenda v63.
- 15/12 13:17 UTC · Ford: hueco martes 15/12 18:30. invalid_grant; código LKNH-WZZK enviado.
- 15/12 13:47 UTC · Código LKNH-WZZK caducado sin aprobar; sigue invalid_grant.
- 15/12 14:53 UTC · Preproducción: lote 4/4 sin cambios. Agenda v64.
- 15/12 17:48 UTC · Repaso canal: 21 subs, 33.897 vistas (+0). Oficina: canal v102, publicar v128.
- 15/12 17:53 UTC · Preproducción: lote 4/4 sin cambios. Agenda v65.
- 15/12 19:17 UTC · Ford: hueco largo miércoles 16/12 18:00 (Largo 05 ya producido). invalid_grant; código TSN-KMG-XFDV enviado.
- 15/12 19:47 UTC · Código TSN-KMG-XFDV caducado sin aprobar; sigue invalid_grant.
- 15/12 20:53 UTC · Preproducción: lote 4/4 sin cambios. Agenda v66.
- 15/12 23:48 UTC · Repaso canal: 21 subs, 33.897 vistas (+0). Oficina: canal v103, publicar v129.
- 16/12 05:48 UTC · Repaso canal: 21 subs, 33.897 vistas (+0). Oficina: canal v104, publicar v130.
- 16/12 08:53 UTC · Preproducción: lote 4/4 sin cambios. Agenda v67.
- 16/12 09:23 UTC · Investigación diaria: ideas 154-157 (gafas, hombre inmortal, almacén Black Eagle, largo GTA 6 Online). Recomendadas: gafas + almacén. Bulos X: «no habrá online», «hype -90%». Oficina: referentes v26, largos v26, virales v29, investigacion v61, tendencias v30.
- 16/12 11:48 UTC · Repaso del canal (Taison): 33.897 visualizaciones (+0), 21 suscriptores; canal v105, publicar v131.
- 16/12 11:53 UTC · Preproducción: lote 4/4 (28, 39, 41, 42) sin cambios; agenda v68.
- 16/12 13:20 UTC · Ford: hueco largo mié 16/12 18:00; permiso caducado (invalid_grant), código nuevo enviado a Adam (30 min).
- 16/12 13:50 UTC · Ford: el código CPX-CVB-FKJC caducó sin aprobar; Largo 05 sigue sin subir.
- 16/12 14:53 UTC · Preproducción: lote 4/4 sin cambios; agenda v69.
- 16/12 17:48 UTC · Repaso del canal: 33.897 visualizaciones (+0), 21 suscriptores; canal v106, publicar v132.
- 16/12 17:53 UTC · Preproducción: lote 4/4 sin cambios; agenda v70.
- 16/12 19:20 UTC · Ford: hueco Short jue 17/12 00:30; permiso caducado, código nuevo enviado a Adam (30 min). El hueco del Largo 05 (mié 18:00) pasó sin subir.
- 16/12 19:50 UTC · Ford: el código XFR-TJH-ZHHZ caducó sin aprobar; nada subido.
- 16/12 20:53 UTC · Preproducción: lote 4/4 sin cambios; agenda v71.
- 16/12 23:48 UTC · Repaso del canal: 33.897 visualizaciones (+0), 21 suscriptores; canal v107, publicar v133.
- 17/12 05:48 UTC · Repaso del canal: 33.897 visualizaciones (+0), 21 suscriptores; canal v108, publicar v134.
- 17/12 08:53 UTC · Preproducción: lote 4/4 sin cambios; agenda v72.
- 17/12 09:23 UTC · Investigación diaria: ideas 158-161 (cámara del turista, Electric Fang, perro fiel 🟡, LARGO Ultimate Edition); recomendadas cámara y Electric Fang; bulos: PC 25/12 y retraso al 17/12. Oficina: referentes v27, largos v27, virales v30, investigacion v62, tendencias v31.
- 17/12 11:48 UTC · Repaso del canal: 33.897 visualizaciones (+0), 21 suscriptores; canal v109, publicar v135.
- 17/12 11:53 UTC · Preproducción: lote 4/4 sin cambios (🔥 28 7,7 · 41 7,0 · 42 6,4); agenda v73.
- 17/12 12:05 UTC · ⏸️ **PROYECTO EN PAUSA (Adam).** Desactivadas las 4 rutinas: repaso del canal (trig_017hV7…), preproducción (trig_016LhT…), investigación diaria (trig_01KUgB…) y fábrica Ford (trig_01QFrk…). Nada de producir ni subir hasta que Adam dé la señal. Para volver: reactivar esas 4 rutinas (enabled=true) y pedir un permiso nuevo de YouTube. Pendiente al volver: Shorts 40, 38, 37 y 35 y Largo 05 (borrador).
