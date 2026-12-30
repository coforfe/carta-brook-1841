# Informe de trabajo: dos cartas de Brook, 1841

[Volver al resumen](README.es.md)

Registro de lo hecho, en orden. **Comprobado** es lo visto en las imágenes o medido aquí; **inferido**, una conclusión con su motivo; **NO VERIFICADO**, lo que dice otra fuente o falta por mirar.

## 1. Qué había

El expediente trae la clave, cinco cartas numeradas y una sin número. Cuatro tienen su traducción de la época, encima de los números o en hoja aparte. Dos no: la de la imagen 14 y la de las imágenes 23 y 24. Son las que se leen aquí.

## 2. La clave

- **Comprobado.** La imagen 6 numera la frase letra a letra, del 1 al 141. La «ch», la «rr» y la «ñ» ocupan una casilla. Las reglas de la hoja: los números se separan con puntos y las palabras con una raya.
- **Comprobado.** La carta de la imagen 5 da la frase entera, que sigue tras «gobernada»: «por el tío vivo y Zaraicejo».
- **Inferido, y luego comprobado por el uso.** Los números del 142 en adelante siguen la cuenta por ese final. En la carta del 7 de octubre hay 91 números mayores de 141, con 17 valores distintos, y todos dan la letra que pide la palabra. El 163 no sale nunca.

## 3. Prueba 1: la clave contra las letras de la época

La carta n.º 1 (imágenes 18 y 19) lleva una letra encima de cada número. Se copiaron 275 parejas. La clave da la misma letra en 272. Las otras tres:

| Número | Letra de la época | Letra de la clave | Explicación |
|:---:|:---:|:---:|:---|
| 76 | o | i | en «despacio»; el 77 es «o»: parece un descuido |
| 110 | no se ve bien | v | — |
| 110 | b | v | en «escribiremos», por ortografía |

**Control negativo.** Con la frase corrida un puesto o dos, coincide entre el 0,4 % y el 8,7 %.

## 4. Prueba 2: segunda copia a ciegas

Otro lector, también un modelo de Claude, copió los números de las dos cartas desde recortes de las imágenes. No conocía la clave, el tema ni la primera copia. Quien hizo la primera copia sí conocía la clave.

| Carta | Números, 1.ª copia | Números, 2.ª copia | Iguales |
|:---:|:---:|:---:|:---:|
| n.º 3 | 399 | 400 | 398 |
| 7 de octubre | 488 | 490 | 486 |

**Los sitios distintos,** mirados otra vez en la imagen. Las dos copias se conservan sin corregir.

| Carta | Renglón | 1.ª copia | 2.ª copia | Decisión |
|:---:|:---:|:---:|:---:|:---|
| n.º 3 | 1 | 89 | 8.9 | 8.9: hay un punto. «Navarra» |
| 7 de octubre | 8 | 132 | 139 (o 132) | 132; las dos dan «a» |
| 7 de octubre | 12 | — | 1 (dudoso) | trazo suelto sobre la raya; no se cuenta |
| 7 de octubre | 22 | 30 | 2 (o 3) | borroso, junto al margen; «e» por la palabra, «aunque» |
| 7 de octubre | 27 | (k.) | 7 (o 1) | la «k» de la firma, unida a la rúbrica |

## 5. Edición y cuenta

`analisis/edicion.py` obliga a que cada letra de la lectura sea la que da su número. Donde no lo es, hay que marcarla. La cuenta sale de ahí.

| | n.º 3 | 7 de octubre | Las dos |
|:---|:---:|:---:|:---:|
| Números | 400 | 488 | 888 |
| Palabras en números | 67 | 101 | 168 |
| Palabras limpias | 64 | 97 | 161 (95,8 %) |
| Letras | 404 | 492 | 896 |
| Letras en palabras limpias | 378 | 460 | 838 (93,5 %) |
| Letras que da la clave sin tocar nada | 401 | 488 | 889 (99,2 %) |

Las siete palabras que no salen limpias están en la página, con su motivo.

## 6. Fechas

- **Comprobado.** La última carta dice «7. 8bre». La n.º 1, «Madrid 23 agosto»; la n.º 4, «11 de 7bre»; la n.º 5, «el 22 de 7bre».
- **Inferido.** El año es 1841. León, Concha, Istúriz, Narváez y O'Donnell preparan un golpe contra Espartero, y el levantamiento fue en octubre de ese año. PARES pone 1840.
- **Inferido.** La n.º 3 va entre el 28 de agosto y el 11 de septiembre, por el número y porque repite asuntos de la 2 y la 4.
- **NO VERIFICADO.** Que la imagen 16 («En 28 agto») sea la carta n.º 2.

## 7. Quién es Brook

PARES lo identifica con Eugenio de Aviraneta. No hemos encontrado con qué motivo. En contra hay tres indicios débiles:

- La «Clave de Aviraneta» del expediente es otra lista.
- Brook escribe desde Madrid como quien vive allí: «Herrera y yo seguimos en nuestras casas».
- La [biografía de la Real Academia de la Historia](https://historia-hispanica.rah.es/biografias/5312-eugenio-de-aviraneta-e-ibargoyen), de Carmen Caro Jaureguialzo, no menciona la conjura de 1841. Dice que en 1840 fue a Francia con un encargo y que desde entonces llevó una vida tranquila.

NO VERIFICADO.

## 8. Lecturas anteriores

Se buscó «Brook» con 1841 y con Aviraneta en internet, en Cyphersolver y en los dos artículos citados. No hemos encontrado ninguna lectura anterior. No se han mirado libros ni tesis.
