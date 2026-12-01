# Subir vídeos al canal (API oficial de YouTube)

Petición de Adam (30/11-01/12/2026): «a partir de ahora tú me subas los vídeos». Configurado el 01/12/2026.

## Cómo funciona
- App de Google Cloud **VCDT Subidas** (proyecto de Adam, modo **prueba**, Adam como usuario de prueba). Cliente OAuth **VCDT2** (tipo «TV y dispositivos de entrada limitada»).
- Permiso con `google.com/device` (código corto). Nunca la contraseña de Adam.
- Credenciales SOLO en el contenedor: `/root/.vcdt/` (client_id, secreto, token.json; permisos 600). **Nunca en el repositorio.**
- El token se pide en `https://www.googleapis.com/oauth2/v4/token` (en `oauth2.googleapis.com` el proxy añade otra credencial antigua y Google se queja).
- Herramienta: `python shorts/subir_youtube.py canal | short NN | largo NN | estado <id>`. Registro en `docs/subidas.json`.

## Calendario (Adam, 01/12/2026)
Lunes 2 Shorts · Martes 2 Shorts · Miércoles 1 largo · Jueves 2 Shorts · Viernes 2 Shorts · Sábado 2 Shorts · Domingo 1 largo.
Shorts a las 00:30 y 18:30 de Madrid; largos a las 18:00. Huecos: `python shorts/calendario.py semana`. Lo produce y sube Ford solo (14:17 y 20:17).
- **Largos: NUNCA se publican ni se programan** (Adam, 01/12/2026). Ford los sube en privado sin fecha (quedan en borradores de YouTube), marca el hueco en docs/subidas.json (campo "hueco") y pega en el chat el prompt de miniatura completo, listo para copiar. Adam hace la miniatura con ChatGPT y publica él a mano.

## Reglas
- Se sube en **privado** con título, descripción, etiquetas, categoría Juegos, inglés, «Hecho para niños: No», «Contenido alterado: No».
- Después se **programa** (`publishAt`) cada Short: uno por noche a las 00:30 de Madrid.
- **Vídeos largos: NO se programan** (regla de Adam, 01/12/2026). Se quedan en privado sin fecha, como borrador, para que Adam ponga la miniatura hecha con el prompt de ChatGPT y lo publique él.
- ⚠️ Mientras Google no audite la app, YouTube puede dejar los vídeos de la API bloqueados en privado aunque estén programados. Se comprueba tras la primera hora programada; si siguen privados, Adam los pasa a Público en YouTube Studio (1 toque).
- No se puede: fijar comentarios ni subir subtítulos (el permiso «youtube» del modo TV no lo cubre). El comentario fijado lo pone Adam (texto en «Listo para subir»).

## Renovar el permiso
- En modo prueba el permiso caduca cada **7 días**, y también se pierde si el contenedor se reinicia. Entonces: el equipo pide un código nuevo (`device/code`) y Adam lo escribe en google.com/device → Permitir.
- Si se pierde el secreto del contenedor: Adam crea un cliente nuevo y lo pone en el formulario seguro.
