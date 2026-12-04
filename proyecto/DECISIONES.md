# Proyecto YGO TikTok — registro de decisiones

> ESTADO al 1/12/2026: proyecto retomado a pedido de Bruno, en MIGRACIÓN de su cuenta laboral de Claude a su cuenta personal.
> 3/12/2026: música nueva (mix de phonk, 40 canciones) y clave en el Drive personal. Sin avisos semanales agendados. Los borradores del 1/11 (TikTok 412900174 · YouTube 412900211) siguen como borradores.
> 3/12/2026: especial YCS Santiago 2026 PUBLICADO 13:05 (Chile), público, pista p13 (UNHOLY, desde el inicio), rotación confirmada.
>   TikTok https://www.tiktok.com/@vruno_/video/7715111104204082438 (uuid 4090060949276345240)
>   YouTube https://www.youtube.com/shorts/iDCRoPKoXVA (uuid -1297447733874242125)
>   Ojo: Shorts de 1–3 min con reclamo de Content ID quedan bloqueados en YouTube; revisar reclamos tras publicar.
> 3/12/2026 17:46: especial Regional WCQ Ridgeland 2026 (29/11, 200 jugadores, top 8, 6 listas) PROGRAMADO vie 4/12 13:00, público,
>   pista p23 (Devil's Holidays). TikTok uuid 5886908340729104742 · YouTube uuid -8240046634614698977.
>   Tras publicarse: `python3 elegir_pista.py --confirmar "Ridgeland WCQ 2026"`.
> 3/12/2026 21:55: Bruno pasa el proyecto a un Proyecto de Claude; instrucciones en proyecto/INSTRUCCIONES_PROYECTO_CLAUDE.md.
> Pendientes: inicio suave de canciones (desde el inicio vs. desde el ritmo fuerte; se enviaron ambas versiones el 3/12),
>   borradores del 1/11, reagendar avisos semanales.

## Cuenta y publicación
- Publicación vía Metricool (plan Free, límite 20 posts). Marca ID 7638648, TikTok @vruno_, zona horaria America/Santiago.
- Cada post público requiere aprobación explícita de Bruno en el chat antes de programarse.

- Imágenes: se suben como JPG al repo público GitHub vruno8/ygo-tiktok-media, carpeta `AAAA/semana-AAAA-MM-DD/`,
  y se pasan a Metricool como URL raw.githubusercontent.com (Metricool las copia a su almacenamiento).
  Google Drive descartado: la integración de Metricool con Drive es solo para planes pagados.
- TikTok conectado como cuenta PERSONAL: autopublica y acepta carruseles de hasta 35 fotos; música solo aleatoria.

## Piloto
- Semana 19–25 oct 2026, 6 láminas, reprogramado a 25/10/2026 02:25 (Chile), privado (SELF_ONLY), sin música.
- Metricool post id 405454331 (uuid 7415805753760826493; el id cambia en cada edición, el uuid no).
- RESULTADO: publicado OK el 25/10/2026, revisado por Bruno ("se ve bien"). Paso 4 cerrado.
- Música: vía Metricool con TikTok personal NO se puede elegir canción (solo aleatoria). Para música elegida: autoPublish=false y completar en la app.

## Operación semanal (desde paso 5, acordado 25/10/2026)
- Aviso agendado a ESTE chat cada domingo 10:00 (Chile); al terminar cada semana se agenda el siguiente.
- Flujo: investigar → JSON → render_semana.py → GitHub → borrador Metricool → vista previa en chat → "sí" de Bruno → programar.
- Publicación: domingo 19:00, PÚBLICA en TikTok y YouTube directamente desde Metricool (Bruno no debe entrar a las apps a cambiar privacidad), con música de la rotación incrustada en el video (revisar música tras 3 semanas con métricas).
- Aprobación: "sí" explícito en el chat. Si llega después de las 19:00 → publicar 15 min después. Sin respuesta al lunes 12:00 → se salta la semana.
- Procedimiento detallado: RUNBOOK.md.

## YouTube Shorts (acordado 25/10/2026)
- Canal conectado en Metricool (UCBPpcx4ytiA_Ao50i-tEndA).
- Mismas láminas convertidas a video vertical (~30 s: portada 4 s, noticias 6 s c/u, fuentes 4 s, fundido 0,5 s).
- madeForKids = false (contenido NO dirigido a niños; no implica restricción 18+).
- Sin audio por ahora. Si Bruno entrega un MP3 con licencia, se incrusta en el video.
- Una sola aprobación cubre TikTok + YouTube.
- Short piloto: programado 25/10/2026 02:56, privado, Metricool id 405462857 (uuid 2928272605170385166).
  Metricool aceptó el MP4 desde raw.githubusercontent.com pese al content-type genérico.
- YouTube: título "Resumen Yu-Gi-Oh! | DD al DD mes #shorts", categoría GAMING, tags yugioh/yugioh tcg/yugioh español + tema.

## Formato video para ambas redes (instrucción de Bruno, 25/10/2026 23:18)
- TikTok y YouTube reciben el MISMO video vertical 1080×1920 (reemplaza el carrusel de TikTok).
- 10 s por lámina, fundido 0,5 s. Portada dice "Sigue mirando ▸▸". 6 láminas = 60 s.
- Música (desde 3/12/2026): ver sección "Música: mix de phonk". La música anterior (04, 06, 14) quedó RETIRADA.
- Audio: se recorta el silencio inicial (~1,1 s), nivelado a -14 LUFS, fundido de salida 2,5 s.
- Interlude (23 s, 3 frases con pausas): se unen las frases sin pausas y se repite en bucle con transición de 1 s.
- Herramientas: render_semana.py (modo video) + make_video.py.
- Estado: muestras enviadas el 25/10 23:30, PENDIENTE visto bueno de Bruno.

## Especiales de torneo
- Formato aprobado por Bruno (25/10/2026): portada, reparto, 1 lámina por lista con la lista COMPLETA en grilla de texto
  (franja de color por tipo de carta, cantidades, marcas PROH/LIM del banlist vigente), cierre con pregunta y fuentes.
- Sin ilustraciones oficiales de cartas (decisión de Claude: no reproduce arte de Konami en contenido publicado).
- YCS Houston 2026: programado 26/10/2026 12:00 Chile, PÚBLICO.
  YouTube id 406179788 (uuid 2839759467113367336) · TikTok id 406179805 (uuid 7518058148912844050). Música: 06.
- La rotación de música avanza con CADA publicación (semanal o especial).

## Mejoras visuales v3 — APROBADAS por Bruno (26/10/2026 20:28), estándar para semanales y especiales
- Neones de títulos (letreros, posición, etiquetas) parpadean en bucle irregular, tipo "mal estado".
- Listas ordenadas Monstruos → Mágicas → Trampas con subtítulo por grupo; Extra por Fusión → Sincronía → Xyz → Link.
- Estado de cartas con emojis: 🚫 prohibida · 1️⃣ limitada · 2️⃣ semilimitada (lista vigente, vía API YGOPRODeck).
- Música al 50% de volumen (≈ -20 LUFS) con entrada suave de 1,5 s.
- Listas de más de 50 cartas distintas pasan a 4 columnas; nombres largos ocupan 2 celdas.
- El parpadeo también se aplica al resumen semanal (render_semana.py en modo video).
- Prueba: Regional WCQ Santiago 2026 (17/10, 128 jugadores). Solo 6 de 8 listas publicadas. Regenerado con 06. NO programado en Metricool.

## Contador del límite del plan Free de Metricool (pedido por Bruno 26/10/2026)
- Regla oficial (help.metricool.com, "Main differences between Free and paid plans"):
  20 publicaciones POR MES CALENDARIO; cuenta UNA POR CADA RED (TikTok + YouTube = 2);
  solo cuentan las PUBLICADAS (los programados y borradores no); se reinicia el día 1.
  Se puede programar más de 20, pero solo se publican 20: la 21 no sale.
- En cada entrega (semanal o especial) informar: "Límite Metricool (<mes>): X de 20 · quedan N".
- Base esperada: 2 por semana → 8 a 10 al mes; espacio para 5 especiales en un mes de 5 domingos.

## Música: mix de phonk (acordado 3/12/2026)
- Bruno entregó un mix "Phonk No Copyright / Royalty Free" (YouTube 6g-Ot_kwutA, 4 h 19 min). El mix se repite desde 01:26:21:
  solo se usa 00:00–01:26:21 (verificado: correlación 0,98 con el inicio).
- Cortado en 40 canciones según la tracklist de Bruno; cada corte cae en un silencio real (desvío < 1 s).
  Catálogo: musica/catalogo.json (id p01–p40, artista, título, segmentos de música, duración, intro suave).
- Rotación ALEATORIA sin repetir: `python3 elegir_pista.py <n_laminas>` reserva una al azar entre las no usadas de la vuelta;
  `--confirmar "<post>"` tras publicar. Al usar las 40 empieza otra vuelta (sin repetir la última). Solo elige
  canciones que duran al menos lo que el video (no bucle). Estado en musica/rotacion.json.
- Volumen, fundidos y nivelado: sin cambios (50 %, entrada 1,5 s, salida 2,5 s).
- Copyright: Bruno declara que el mix es libre de derechos.

## Almacenamiento de la música
- MP3 cifrados con AES-256 en el repo público: `ygo-tiktok-media/musica/p*.mp3.enc` (no se pueden escuchar sin clave).
- Clave en el Google Drive personal de Bruno (bruno.henriquezua@gmail.com), archivo privado sin compartir
  "ygo-tiktok · clave de música (privado).txt", id 1Fxixc9lxrV6nZ2owTlzXtq1tKLmHiE7B (creado 3/12/2026).
  Recuperación: `musica/recuperar.sh` (verifica huellas SHA-256). Probado: 40 de 40 OK.

## Contenido
- Cobertura: juego de cartas Yu-Gi-Oh! (TCG, OCG, Master Duel, Duel Links). Anime solo si afecta al juego de cartas.
- Cada noticia lleva etiqueta de región: TCG (cian #2EF2FF), OCG (rosa #FF3EA5), MD (lima #C6FF3D).
- Frecuencia: resumen semanal (carrusel: portada + 1 lámina por noticia + fuentes).
- Tono: estilo 4 "cercano" — hechos + pregunta final a la audiencia. Sin opiniones de meta.
- Fuentes: Konami oficial primero; secundarias solo para confirmar.
- Rumores: SÍ se publican, siempre marcados:
  - Lámina propia con cinta amarilla "RUMOR · NO CONFIRMADO", letrero 噂 (rumor) y panel con borde punteado ámbar (#FFB020).
  - Campos fijos: Qué se dice / Origen / Estado ("Sin confirmar por Konami").
  - Fuente no oficial nombrada en la lámina.
  - En la portada y el caption, el ítem va con la palabra "Rumor".
  - Si se confirma después, la semana siguiente se publica como noticia normal.
- Prohibido: arte de cartas, logos de Konami, marcos que imiten cartas, texto de efectos copiado.

## Estilo visual
- ACTIVO: E Cyber Japan (noche, skyline, lluvia, letreros neón verticales en japonés, panel HUD).
  Fuentes: Chakra Petch (latín), Zen Kaku Gothic New (japonés).
- GUARDADO para más adelante: D Vaporwave.
- Descartados: A Hoja de registro, B Foil, C Pop.
- Formato 1080×1920. Tercio inferior libre (overlay de TikTok).
- Render: `render2.py` (Playwright + fuentes @fontsource locales).

## Textos en japonés usados (traducción propia, por confirmar)
- 今週のニュース: noticias de la semana · 速報: último minuto · 新弾: nueva expansión · 決闘者: duelista
- 禁止: prohibido · 世界: mundial · 発売: lanzamiento · 出典: fuente · 噂: rumor

## Registro semanal
- Semana 26 oct – 1 nov 2026: video 60 s, pista 04, 2 BORRADORES en Metricool para 1/11 19:00
  (TikTok id 412900174 · YouTube id 412900211). Esperando "sí" de Bruno. Control agendado lun 2/11 12:00.
  Próximo aviso: dom 8/11 10:00 (trig_01TFDJyFdApcNksZPt5vuFob).
- Corrección detectada: el piloto (privado) del 19–25 oct decía "Immortal Phoenix sin fecha TCG"; la fecha TCG
  ya estaba anunciada (28/1/2027 Europa, 29/1 América según ICv2 del 22/9).

## Cambios del 1/12/2026
- Herramienta de publicación: se evaluó Composio y se descarta. Exige app propia de TikTok sin auditar (solo SELF_ONLY).
  Se sigue con Metricool (menor fricción, ya probado público en TikTok y YouTube).
- Arte oficial de cartas: Bruno lo pidió de nuevo; Claude no lo usa en contenido publicado. Se probó un formato "fichas"
  (grilla tipo editor de mazos, sin arte); queda disponible con "formato_lista": "fichas", pero el estándar sigue siendo "completa".
- extraer_top.py: corregido error de posiciones (filas sin lista ahora actualizan la posición). En Houston y Santiago WCQ no afectó al top 8.
- Torneos hasta Top 16: marcar `en_video` en el JSON; `reparto` en el config permite contar a todos los jugadores, con o sin lista.
- Carta "???" de YGOPRODeck = carta no revelada por el jugador; se muestra como "Carta no revelada".
- Especial YCS Santiago 2026 (28/11, 472 jugadores): 6 listas publicadas del top 16, video 90 s.
  Regenerado el 3/12 con p13 (rotación aleatoria nueva); datos re-verificados contra YGOPRODeck ese día, sin cambios.
