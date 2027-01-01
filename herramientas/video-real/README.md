# Estilo «imágenes reales» (aprobado por Ivan el 26 dic 2026)
Trozos de vídeo y fotos reales de Pexels, degradado oscuro arriba, titular grande Sora con la segunda línea en coral o amarillo que entra a los 0,9 s, una idea por escena (3-5 s), cierre turquesa con pregunta y logo.
- `get.sh ID`: descarga un vídeo de Pexels por su número (el que va al final de pexels.com/video/...-ID/). Fotos: https://images.pexels.com/photos/ID/pexels-photo-ID.jpeg?auto=compress&cs=tinysrgb&w=1600
- Buscar los ID con WebSearch limitado a pexels.com. www.pexels.com no se abre desde la consola; videos. e images.pexels.com sí.
- `r.py`: textos y láminas (Playwright). `v.sh`: montaje. Cambiar rutas, textos, clips y tiempos; las fuentes y el logo están en shorelit/demo, web/public.
- Antes de dar por buena una pieza: mirar fotogramas de cada escena. Fallos ya vistos: marcas visibles en portátiles o rótulos, objetos raros en la mesa, texto sobre caras, letra pequeña de menos de 30 px, paisaje nórdico en un piso «de costa», dato mal formulado, prometer una visita cerrada (Shorelit la propone).
- Si el lugar no es el que se nombra: «Imágenes de archivo». Música: carpeta audio/.
Clips usados en el piloto: 15117440, 8947454, 14388911, 4065629, 8814190, 7646611. Fotos: 8807710, 17653072, 31871398, 33739349, 4093855, 7489096.
Clips del 29 dic: 6829913, 6786427, 7550765, 7970349. Fotos: 4159683, 28436094, 3340980, 18140355, 20843248 (Cadaqués: difuminar matrículas de barcas y rótulo). Logo y fuentes sin acceso a shorelit/demo: https://shorelit.es/img/logo-reverse.svg y logo.svg; Sora y Manrope de raw.githubusercontent.com/google/fonts.

Clips del 30 dic: 31819589 (Mallorca), 15044558 (Valencia), 30181390 (Tenerife), 34157668 (Málaga), 8255948, 6781972. Fotos: 38055507 (Cartagena: difuminar rótulos), 13114931, 6396082, 2871008, 9510769; fotograma de 19733605 (Garachico).
Vídeos nuevos de Pexels que get.sh no encuentra (404): abrir la página del vídeo con WebFetch y pedir la URL exacta de videos.pexels.com (sale en el enlace «Edit in Canva»); esa sí se descarga con curl.

Clips del 31 dic: 28159919 (torre del reloj de la Puerta del Sol, Madrid), 12806807 (uvas), 7560581, 4354915 (ascensor), 6964247, 5534310 (perro), 8292929 (llaves), 14875800 (fuegos). Fotos: 1626664 (uvas en la mesa), 10135395 (perro en balcón). Truco: si el texto tapa lo importante, bajar el clip 480 px y rellenar arriba con su reflejo bajo el degradado.

Clips del 1 ene: 5274078 (calle de Londres: matrículas, logo de furgoneta y rótulo difuminados), 34770607 (Berlín: matrículas difuminadas), 7251015 (mujer con móvil en tranvía; usar desde 7,5 s, antes sale un anuncio en polaco). Fotos: 10296291, 14589881 (anuncio del autobús difuminado) y 4803655 (Tower Bridge), 28733346 (Múnich), 10597608 y 35448862 (roscón), 38492358 (barco en Ámsterdam: rótulo borrado), 18800461 (Ámsterdam), 19284574 (Berlín), 32161486 (17 de mayo en Oslo). No usar 12703243: teclado cirílico.
`difuminar.py MODO ENTRADA SALIDA`: difumina matrículas y rótulos que se mueven, con puntos por tiempo (cambiar T y P en cada clip).

Clips del 2 ene: 12890902 (Lisboa desde el aire; tiene cortes internos en 22,8, 28,2, 35,2, 40,2 y 44,8 s: elegir tramos entre ellos), 31366732 (Praça do Comércio), 19909760 y 19909754 (calles de Lisboa: rótulos de comercios, usarlos solo desenfocados), 7578843, 5657775 (parejas; bajados 680 px bajo fondo azul marino), 7196309 (libreta). Fotos: 16343720, 19513614, 34440892 (Lisboa), 12676356 (Oporto), 7218514 (pareja; logo del portátil borrado). No usar 15250414: tranvía de Oporto con anuncio.
Si el dato es de un área metropolitana, decir «Greater Lisbon», no «Lisbon»: el municipio tiene otra cifra.

Clips del 3 ene (interiores y ciudades): 3770033, 7533207, 5824189 (salones), 5823706, 7578550 (dormitorios; el segundo solo los 3 primeros segundos y recortando 20 px arriba y abajo, tiene una línea negra), 19093288 (París), 28297511 (Estocolmo desde el aire, usado en 41 s y 52 s; descarga en videos.pexels.com/video-files/28297511/12354217_1920_1080_60fps.mp4), 8960457 (pareja y agente, bajado 200 px con reflejo arriba), fotograma de 4979711 (París). Fotos: 7937668 (plano), 37978002 (Berlín), 21802600 (Ámsterdam), 30683465 (Londres). No usar 29327554 (rótulos de periódicos en Estocolmo), 7125838 (letras en la pared) ni 4307518 (pizarra con texto).
En español «3 habitaciones» se entiende como 3 dormitorios: para contar salón y dormitorios, decir «estancias».
