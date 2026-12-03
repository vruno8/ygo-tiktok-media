# Música del proyecto (cifrada)

40 canciones cortadas de un mix de phonk libre de derechos (catálogo: `catalogo.json`).
Están cifradas (AES-256) porque este repositorio es público.
La clave está en el Google Drive personal de Bruno: "ygo-tiktok · clave de música (privado).txt".

Recuperar: `bash musica/recuperar.sh <archivo_con_clave> /home/claude/ygo-tiktok/musica`
Rotación aleatoria sin repetir: `proyecto/elegir_pista.py` (estado en `proyecto/musica/rotacion.json`).
