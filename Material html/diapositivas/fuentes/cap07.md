---
modulo: ../../07_LPF_Arrays.html
agenda: si
duracion: 90
---

<!--
  Capítulo 7 · Arreglos.
  El capítulo tiene 12 horas en el syllabus; se suponen 90 minutos de exposición y el resto
  de práctica con el material (los tres interactivos, las trazas, el cuestionario integrador
  y el cuestionario de Moodle). Si se reparte en dos sesiones, el corte natural está entre
  las secciones 3 y 4: una dimensión primero, dos dimensiones y la hoja después.

  Se proyecta el pseudocódigo, que es lo que se evalúa. Un segundo lenguaje aparece en
  columna donde comparar es el punto, y en este capítulo lo es a menudo: los lenguajes
  difieren justo en lo que se enseña (desde dónde se cuenta, cómo crece un arreglo). La
  sección 6 es solo de VBA, porque trata la hoja de Excel.

  El arco:
  · La pregunta de la clase: una macro promedia doce cuotas de 250 000 y da 230 769,23.
    Ninguna cifra está mal escrita. ¿Qué falló?
  · Lo que hace falta para responderla, y para no repetirla: qué es un arreglo (1), cómo se
    declara y desde dónde se cuenta (2), cómo se recorre (3), cómo se guarda una tabla (4),
    cómo crece (5), cómo va y vuelve de la hoja (6) y qué se gana al dejar guardado un
    resultado (7).
  · La respuesta, en el cierre: `Dim cuotas(12)` tiene trece casillas, de la 0 a la 12, y la
    primera, que nadie llenó, vale cero. Casi todos los errores del capítulo caben en la
    misma pregunta: ¿de dónde a dónde va este arreglo? Se le pregunta al arreglo; no se
    escribe a mano.

  Quedan fuera, para el material: el E8 de tres variables o un arreglo, `Option Base`, los
  índices negativos de Python y de R, la traza del otro proyecto, el mayor y el menor, `sum`
  y `max`, el E7 del comité, el «ordene los pasos» del total por trimestre, la casilla que
  no existe en dos dimensiones, el vector de R que crece sin avisar, la traza de los otros
  seis movimientos, `CurrentRegion` y `Resize` en detalle, la celda sola que no es un
  arreglo, `Value2`, la traza del plan de abono constante, el código de la matriz de
  covarianzas, el E8 de las dieciséis celdas, el emparejamiento y el glosario.
-->

## Doce cuotas de 250 000. La macro informa un promedio de 230 769,23. ¿Qué falló? {.gancho etiqueta="La pregunta de hoy"}

La declaración dice `Dim cuotas(12) As Currency`, el ciclo llena de la 1 a la 12 y el promedio divide la suma entre el número de casillas. Ninguna cifra está mal escrita. El caso es inventado.

???
Es la apertura de la sección 2 del capítulo. Pedir una hipótesis rápida y anotarla: ¿la suma, la división, el tipo? Nadie va a decir «el arreglo», y esa es la clase. Usted viene leyendo `cartera[i]`, `cuota[i]` y `datos(1 To 5, 1 To 1)` desde el capítulo 1 sin que nadie le haya dicho qué son ni por qué una empieza en 0 y otra en 1. Transición: primero, para qué sirve una variable así.

# Del dato suelto al arreglo {seccion=cap1}

> El simulador del capítulo 5 calculó los intereses a 12, 24 y 36 cuotas. Un cliente pregunta cuánto más paga a tres años que a uno. El programa tuvo las dos cifras y no puede restarlas.

???
Cuando calculó la tercera, la primera ya no estaba en ninguna variable. La asesora hace la resta a mano, con dos números copiados de la pantalla. La pregunta de la sección: dónde guarda un programa veinte resultados sin inventarse veinte nombres.

## Un arreglo es una variable con casillas, y el número de la casilla sí se puede calcular {columnas=1:1 fuente="Microsoft (2018h), In this article"}

| Tres variables sueltas | |
|---|---|
| `intereses12` | 1 001 599,15 |
| `intereses24` | 1 981 784,47 |
| `intereses36` | 3 014 862,39 |

Tres nombres. El código tiene que escribir cada uno.

|||

| Un arreglo: `intereses` | |
|---|---|
| Casilla 1 | 1 001 599,15 |
| Casilla 2 | 1 981 784,47 |
| Casilla 3 | 3 014 862,39 |

Un nombre y un **índice**: `intereses[3]`.

???
Una variable guarda un valor: el nuevo borra el anterior. Con tres nombres el ciclo deja de servir, porque el nombre de una variable se escribe en el código y no se calcula: habría que copiar el cálculo tres veces. Las cuatro palabras del capítulo: arreglo, elemento (el valor de una casilla), índice (el número que dice cuál) y tamaño (cuántas casillas). Microsoft en español dice «matriz» para cualquier arreglo; el curso reserva «matriz» para el de filas y columnas. En Python hace este trabajo la lista y en R, el vector. Transición: el simulador, con ese cambio.

## El índice es la variable del ciclo: la misma línea llena otra casilla en cada vuelta

```pseudo El simulador del capítulo 5, ahora guardando {resaltar=5}
intereses <- [0, 0, 0]              // una casilla por plazo
Para anios <- 1 Hasta 3 Hacer
    n     <- 12 * anios
    // cuota, saldo y total del plazo: el cálculo del capítulo 5
    intereses[anios] <- total       // se guarda, no se escribe
FinPara

// Los tres resultados siguen ahí después del ciclo
Escribir "Diferencia: ", intereses[3] - intereses[1]
//> Diferencia: 2013263.24
```

???
La resta de la asesora es ahora una línea del programa, y está después del ciclo. Con veinte plazos cambiarían dos cosas, el tamaño del arreglo y el límite del ciclo, y ninguna línea del cálculo. Se recortó: el capital de 10 000 000 al 1,5 %, el ciclo interior que acumula los intereses (va resumido en un comentario que no es del material) y dos escrituras. El bloque completo, en los cuatro lenguajes, está en la sección 1. En Python la línea es `intereses[anios - 1] = total`: es la sección que sigue. Transición: a comprobarlo.

## Antes de `Fin` se añade `Escribir intereses[2] - intereses[1]`. ¿Qué escribe? {.pregunta tipo=E2}

- **a.** 980185.32: lo que se paga de más a 24 cuotas que a 12.
- **b.** 1033077.92: lo que se paga de más a 36 cuotas que a 24.
- **c.** 0: al salir del ciclo, `total` volvió a cero y las casillas con él.
- **d.** Nada: da error, porque los resultados anteriores ya no existen.

::: respuesta
**a.** En el pseudocódigo las casillas se cuentan desde 1: 1 981 784,47 − 1 001 599,15. Cada casilla recibió una copia del valor.
:::

???
Es el E2 de la sección. La b sale si se cuentan las casillas desde 0, como hace Python. La c confunde la variable con la casilla: cambiar `total` después no cambia lo que ya se guardó. La d era cierta en el simulador del capítulo 5. El E8 de la sección discute cuándo tres variables se entienden mejor que un arreglo. Transición: ¿y cómo se crea un arreglo en VBA? Ahí está la macro de la apertura.

# Arreglos de una dimensión {seccion=cap2}

> Si el arreglo se declaró con un 12, ¿por qué tiene trece casillas?

???
Es la macro de la apertura. En Python, en R y en el pseudocódigo no hay declaración: la lista y el vector nacen al escribir sus valores. En VBA el arreglo se declara, y normalmente hay que decir su tamaño.

## El número de `Dim cuotas(12)` es el último índice, no el tamaño {fuente="Microsoft (2018h), In this article; Microsoft (2018e), Observaciones"}

```vba La macro de la analista, ejecutada {resaltar=1}
Dim cuotas(12) As Currency, suma As Currency, i As Integer

For i = 1 To 12
    cuotas(i) = 250000
    suma = suma + cuotas(i)
Next i

Debug.Print "Va de " & LBound(cuotas) & " a " & UBound(cuotas)
'> Va de 0 a 12
Debug.Print "Casillas: " & UBound(cuotas) - LBound(cuotas) + 1
'> Casillas: 13
```

???
Según Microsoft, por omisión una matriz se indexa empezando en cero. `LBound` devuelve el menor índice y `UBound` el mayor; el tamaño es el mayor menos el menor, más uno. La casilla 0 vale cero sin que nadie se lo haya asignado: así la mostró Excel. Se quitaron `Option Explicit`, `Sub`, `End Sub` y las dos últimas escrituras, la de la casilla 0 y la del promedio. Transición: la cuenta.

## Son las casillas de `Dim cuotas(12)`: de la 0 a la 12. La primera, sin llenar, vale cero {.dato cifra="13"}

Las doce cuotas suman 3 000 000. Entre doce, el promedio es 250 000; entre trece, 230 769,23.

???
Es la respuesta a la pregunta de hoy; volver a las hipótesis anotadas. La salida: el límite inferior se puede fijar con `To`. `Dim cuotas(1 To 12) As Currency` tiene doce casillas y lo dice en la propia línea. Criterio del docente: en este curso los arreglos de VBA se declaran con sus dos límites, y el primero es 1; es una convención del material, no una regla de VBA. En macros heredadas puede aparecer `Option Base 1` al comienzo del módulo, que cambia el primer índice: ninguna rutina del curso la usa (sección 2). Transición: y los otros lenguajes, ¿desde dónde cuentan?

## Cada lenguaje numera a su modo: el tercer valor no siempre es el 3 {fuente="Python Software Foundation (2026e), Common Sequence Operations; R Core Team (2026), 2.7 Index vectors"}

| Dónde | Los índices van | El tercer valor se pide |
|---|---|---|
| Pseudocódigo | de 1 a 5 | `cuotas[3]` |
| R | de 1 a 5 | `cuotas[3]` |
| VBA, `(1 To 5)` | de 1 a 5 | `cuotas(3)` |
| VBA, `(0 To 4)` | de 0 a 4 | `cuotas(2)` |
| Python | de 0 a 4 | `cuotas[2]` |

> El valor es el mismo, 280 000; lo que cambia es el número con que se pide.

???
Las cinco cuotas son 310 000, 295 000, 280 000, 265 000 y 250 000, datos ilustrativos. Es la tabla del interactivo «El mismo arreglo, contado desde 1 y desde 0» (sección 2). El capítulo 1 lo dejó anunciado. Explica el `memoria[0]` de aquel capítulo: su índice era una dirección, que empieza en cero; aquí los índices cuentan cuotas. Python y R aceptan índices negativos y los entienden distinto: en Python `cuotas[-1]` es la última; en R, todo el vector menos la primera. Transición: si el número cambia, mejor no escribirlo.

## El tamaño y la última casilla se le preguntan al arreglo {columnas=1:1 fuente="Python Software Foundation (2026a), 3.1.3. Listas"}

```pseudo Pseudocódigo
cuotas <- [310000, 295000, 280000,
           265000, 250000]
n <- Longitud(cuotas)

Escribir "Elementos: ", n
//> Elementos: 5
Escribir "Ultima: ", cuotas[n]
//> Ultima: 250000
```

|||

```python Python
cuotas = [310000, 295000, 280000,
          265000, 250000]
n = len(cuotas)

print("Elementos:", n)
#> Elementos: 5
print("Ultima:", cuotas[n - 1])
#> Ultima: 250000
```

???
Ninguna versión escribe el 5 para contar las cuotas ni para pedir la última. Si mañana el acuerdo tiene ocho, cambia lo que crea el arreglo y las demás líneas siguen sirviendo. Comparar la última línea: el pseudocódigo y R piden la casilla `n`; Python, la `n - 1`, porque cuenta desde 0; VBA, la `UBound(cuotas)`. En R es `length(cuotas)`. Se quitaron `Inicio` y `Fin`, y la lista se partió en dos líneas para que quepa. Transición: a contar.

## Sin `Option Base`, un módulo declara `Dim pagos(24) As Currency`. ¿Cuántas casillas tiene? {.pregunta tipo=E2}

- **a.** 24: el número de la declaración es el tamaño.
- **b.** 25: las casillas van de la 0 a la 24.
- **c.** 23: se descuentan la primera y la última.
- **d.** 1: `LBound` y `UBound` devuelven lo mismo en un arreglo recién declarado.

::: respuesta
**b.** Sin `To`, la primera casilla es la 0 y el 24 es la última: 24 − 0 + 1 = 25. Es la macro de las trece casillas, con otro número.
:::

???
Es el E2 de la sección; en el material pregunta qué escribe `Debug.Print UBound(pagos) - LBound(pagos) + 1`, y aquí el enunciado se acortó. Los límites los fija la declaración, no lo que se haya guardado: un arreglo recién declarado ya tiene todas sus casillas. Transición: ¿y si se pide una casilla que no existe?

## El acuerdo tiene cinco cuotas y el programa pide la sexta: tres lenguajes, tres respuestas {fuente="Microsoft (2019g), In this article; Python Software Foundation (2026d), exception IndexError"}

| Lenguaje | Qué pasó al ejecutarlo |
|---|---|
| VBA | Se detuvo: «Error 9 - Subscript out of range» |
| Python | Se detuvo: `IndexError: list index out of range` |
| R | Entregó `NA` y siguió; `cuotas[6] + 1000` dio `NA` también |

> A juicio del docente, la de R es la que más cuidado pide: el `NA` viaja por los cálculos y el problema se nota lejos de donde ocurrió.

???
En Python la sexta casilla sería la 5. `NA` es la marca de dato faltante de R. El manual de R pide que el índice esté entre 1 y la longitud, pero R no se detiene si no lo está; así respondió en la ejecución del capítulo. Con una matriz R sí se detiene, como muestra la sección 4. Transición: un error de índice detiene. Hay otro, más frecuente, que no detiene nada.

## Las cinco cuotas suman 1 400 000. ¿Qué línea falla, y qué total informa la rutina? {.pregunta tipo=E3}

```pseudo Un total que no llega
1  Inicio
2      cuotas <- [310000, 295000, 280000, 265000, 250000]
3      total <- 0
4      Para i <- 1 Hasta 4 Hacer
5          total <- total + cuotas[i]
6      FinPara
7      Escribir "Total del acuerdo: ", total
8  Fin
```

::: respuesta
La **línea 4**: el ciclo no recorre todas las casillas. Informa 1 150 000: la quinta cuota no se suma. La corrección es `Hasta Longitud(cuotas)`.
:::

???
Es el E3 de la sección; la línea es la 4 también en el material. Se tradujo desde un lenguaje que cuenta desde 0, donde la última de cinco casillas es la 4. En Python el mismo descuido es `range(1, len(cuotas))`: se queda sin sumar la primera e informa 1 090 000. Al cliente se le informa una deuda menor que la que firmó. Un índice fuera de rango habría detenido la rutina en VBA y en Python; un ciclo que se queda corto no detiene nada en ningún lenguaje. Transición: la regla.

## Los límites del ciclo se le preguntan al arreglo; no se escriben a mano {.idea}

`Longitud(cuotas)` en el pseudocódigo, `LBound` y `UBound` en VBA, `len` en Python, `length` en R.

???
Es el cierre de la sección 2, y la mitad de la respuesta a la pregunta de hoy. Transición: con los límites claros, a recorrer.

# Recorrer y acumular {seccion=cap3}

> Un proyecto pide 800 000 y devuelve 350 000, 420 000, 380 000 y 510 000. ¿Cuánto deja en total, y en qué mes recupera lo que puso? Ninguna de las dos respuestas está en una casilla.

???
Las cinco cifras están en un arreglo. Para responder hay que pasar por todas, en orden, y llevar una cuenta. El capítulo 5 ya dio las dos piezas: un `Para` que cuenta y un acumulador que suma. Lo nuevo es que el contador hace de índice.

## Recorrer por índice: en cada vuelta, `flujo[i]` es una casilla distinta {columnas=3:2}

```pseudo El acumulado de un flujo de caja {resaltar=4-5}
flujo <- [-800000, 350000, 420000, 380000, 510000]
total <- 0

Para i <- 1 Hasta Longitud(flujo) Hacer
    total <- total + flujo[i]
    Escribir flujo[i], " ", total
FinPara
//> -800000 -800000
//> 350000 -450000
//> 420000 -30000
//> 380000 350000
//> 510000 860000
```

|||

- Los límites salen del arreglo.
- En VBA: `For i = LBound(flujo) To UBound(flujo)`.
- En Python: `for i in range(len(flujo))`.
- En R: `for (i in seq_along(flujo))`.

???
El visualizador «El acumulado de un flujo de caja, vuelta por vuelta» del material lo muestra casilla por casilla (sección 3). En Python, `range(5)` genera los índices 0 a 4: el valor final nunca forma parte de la secuencia. Se quitaron `Inicio`, `Fin` y el comentario. Deja 860 000: primera pregunta del comité. Transición: la segunda pide guardar algo en el momento en que pasa.

## El flujo es −900 000, 400 000, 600 000, −200 000 y 300 000. ¿Qué valor queda en `mes`? {.pregunta tipo=E1 columnas=3:2}

```pseudo El mes de recuperación
total <- 0
mes   <- 0             // 0: todavía no

Para i <- 1 Hasta Longitud(flujo) Hacer
    total <- total + flujo[i]
    Si total >= 0 Y mes = 0 Entonces
        mes <- i
    FinSi
FinPara
```

|||

- **a.** 2: el mes del primer flujo positivo.
- **b.** 3
- **c.** 4: el último mes con un flujo negativo.
- **d.** 5: el mes en que el acumulado es mayor.

::: respuesta
**b.** Los acumulados son −900 000, −500 000, 100 000, −100 000 y 200 000. En la vuelta 5 `mes` ya no vale 0, y no cambia.
:::

???
Es una pregunta del cuestionario del capítulo. La condición tiene dos partes, y la segunda hace que se guarde solo la primera vez. Con el flujo de la sección da el mes 4. En Python la línea es `mes = i + 1`: la casilla 0 es el mes 1. Se quitó la creación del arreglo; el comentario se acortó. Del mismo recorrido sale el E7 de la sección: en el mes 4 el acumulado era 350 000, no 860 000. La traza completa de otro flujo está en la sección 3. Transición: para sumar, el índice sobra.

## Por índice, la variable del ciclo es la posición; por elemento, es el valor {columnas=1:1}

```pseudo Versión A · por índice
total <- 0
Para i <- 1 Hasta Longitud(flujo) Hacer
    total <- total + flujo[i]
FinPara
```

|||

```pseudo Versión B · por elemento
total <- 0
Para Cada valor En flujo Hacer
    total <- total + valor
FinPara
```

> Las dos dejan 860 000 en `total`. Solo la A permite saber en qué mes va sin añadir un contador.

???
Es el comparador E4 de la sección, aquí como exposición: conviene preguntarlo antes de leer la banda. En la B la variable es el valor, 350 000 por ejemplo: con el valor solo no se sabe en qué casilla estaba. Recorrer por elemento es `For Each valor In flujo` en VBA, donde la variable solo puede ser `Variant`; `for valor in flujo` en Python; `for (valor in flujo)` en R. Así recorrían Python y R la cartera de 40 000 créditos del capítulo 2. Transición: por elemento tiene otro límite.

## La variable de un recorrido por elemento recibe el valor de la casilla, no la casilla {columnas=3:2}

```python Duplicar las cuotas, de dos maneras {resaltar=4,8}
cuotas = [310000, 295000, 280000]

for valor in cuotas:
    valor = valor * 2
print(cuotas)
#> [310000, 295000, 280000]

for i in range(len(cuotas)):
    cuotas[i] = cuotas[i] * 2
print(cuotas)
#> [620000, 590000, 560000]
```

|||

- Asignarle a `valor` no cambió el arreglo.
- Para cambiarlo hubo que ir a cada casilla por su índice.
- Pasó igual en R y en VBA.

???
Va en Python porque el pseudocódigo del material no trae este bloque: lo trae en Python, en R y en VBA, y las tres ejecuciones dieron lo mismo. Es una pregunta del cuestionario del capítulo. Con el mismo molde del acumulador se busca el mayor: una variable guarda el mayor visto hasta ahora, empieza en el primer elemento, y cada casilla que lo supera lo reemplaza (sección 3). R y Python traen `sum` y `max`; el capítulo escribe los ciclos porque lo que se evalúa es leer un recorrido. Transición: cuándo cada uno.

## Por elemento para leer; por índice si la posición importa o hay que cambiar el arreglo {.idea}

Ante la duda, por índice: sirve siempre.

???
Es criterio del docente. Por elemento: sumar, contar, buscar si alguno cumple algo. Por índice: en qué mes, cambiar el arreglo, o recorrer dos arreglos a la vez. Si la sesión se parte en dos, el corte natural está aquí. Transición: hasta ahora, una fila de casillas. ¿Y una tabla?

# Arreglos de dos dimensiones {seccion=cap4}

> Tesorería recibe el recaudo de tres oficinas en cuatro trimestres: doce cifras. En un arreglo de doce casillas caben, pero la séptima no dice de qué oficina es ni de qué trimestre.

???
Le piden el total de cada oficina y, al rato, el de cada trimestre. La pregunta de la sección: cómo se guarda una tabla sin perder cuál número es de qué fila y de qué columna.

## Una casilla de una matriz se pide con dos índices: primero la fila, después la columna {columnas=3:2 fuente="Microsoft (2018h), Using multidimensional arrays"}

```pseudo Recaudo en millones: oficina por trimestre
recaudo <- [[120, 135, 128, 142],
            [210, 198, 225, 240],
            [ 95, 102,  99, 110]]

Escribir recaudo[2, 3]
//> 225
Escribir Filas(recaudo), " ", Columnas(recaudo)
//> 3 4
```

|||

| | Oficina 2, trimestre 3 |
|---|---|
| Pseudo | `recaudo[2, 3]` |
| R | `recaudo[2, 3]` |
| VBA | `recaudo(2, 3)` |
| Python | `recaudo[1][2]` |

???
El curso llama matriz al arreglo de dos dimensiones. En VBA se declara `Dim recaudo(1 To 3, 1 To 4)`; sin `To`, cada dimensión empieza en 0, y `Dim MyArray(10, 10)` tiene 11 filas y 11 columnas. Python no tiene un tipo aparte: la tabla es una lista de filas, y por eso lleva dos pares de corchetes y cuenta desde 0. Tiene un tamaño por dimensión, y sus elementos son el producto: 3 × 4 = 12. Las escrituras del bloque se abreviaron: en el material llevan su rótulo y van en tres líneas. Datos ilustrativos. La hoja de Excel es una matriz: `Cells(fila, columna)` pedía una celda en ese mismo orden. Transición: el tamaño, por dimensión.

## Con `Dim pagos(1 To 12, 1 To 3)`, ¿qué escribe `UBound(pagos, 2) & " " & UBound(pagos)`? {.pregunta tipo=E2}

- **a.** 12 3: el 2 pide las filas, y sin segundo argumento se piden las columnas.
- **b.** 3 12: la segunda dimensión llega hasta 3 y, sin argumento, se pregunta por la primera.
- **c.** 3 36: sin segundo argumento, `UBound` devuelve el total de elementos.
- **d.** 2 12: la segunda dimensión es la número 2.

::: respuesta
**b.** El segundo argumento de `UBound` dice de cuál dimensión se pregunta; si se omite, se supone la 1.
:::

???
Es el E2 de la sección, con las opciones acortadas. Una fila por mes y una columna por producto: 36 elementos, pero ninguna de las dos llamadas pregunta eso. En R son `nrow` y `ncol`; en Python, `len(recaudo)` cuenta las filas y `len(recaudo[0])` los elementos de la primera. Transición: recorrerla.

## Dos ciclos anidados recorren la matriz, y el que va por fuera decide qué se totaliza {columnas=3:2 fuente="Microsoft (2018h), Using multidimensional arrays"}

```pseudo El total de cada oficina {resaltar=1,3}
Para i <- 1 Hasta Filas(recaudo) Hacer
    subtotal <- 0
    Para j <- 1 Hasta Columnas(recaudo) Hacer
        subtotal <- subtotal + recaudo[i, j]
    FinPara
    Escribir "Oficina ", i, ": ", subtotal
FinPara
//> Oficina 1: 525
//> Oficina 2: 873
//> Oficina 3: 406
```

|||

- El de fuera elige la fila; el de dentro recorre sus columnas.
- El subtotal se pone en cero una vez por oficina.
- Para el total de cada trimestre, los mismos dos ciclos cambiados de lugar: 425, 435, 452 y 492.

???
Es el anidamiento de la sección 5 del capítulo 5. Preguntar antes de mostrar la tercera viñeta qué habría que cambiar para el total por trimestre: es el «ordene los pasos» E5 de la sección. Se quitaron la creación de la matriz y el total general, 1 804. Transición: dos trampas al crear la tabla, y ninguna da error.

## Dos tablas que se crean sin error y quedan mal {columnas=1:1 fuente="R Core Team (s. f.-b), Arguments; Python Software Foundation (2026f), ¿Cómo puedo crear una lista multidimensional?"}

```r R llena por columnas si no se le dice otra cosa
por_columnas <- matrix(valores, nrow = 3)
print(por_columnas[2, 3])
#> [1] 240

por_filas <- matrix(valores, nrow = 3,
                    byrow = TRUE)
print(por_filas[2, 3])
#> [1] 225
```

|||

```python En Python, multiplicar una fila no la copia
tabla = [[0] * 4] * 3
tabla[0][0] = 5
print(tabla)
#> [[5, 0, 0, 0], [5, 0, 0, 0], [5, 0, 0, 0]]
```

???
`valores` son las doce cifras del recaudo, escritas fila por fila. La primera matriz de R es una tabla válida con las cifras en otro sitio. En Python, replicar una lista con `*` no crea copias sino referencias: un cambio en una fila aparece en todas; el arreglo es armarla fila por fila con `append`. Se quitaron la línea que crea `valores`, el comentario y la segunda mitad del bloque de Python; la llamada con `byrow` se partió en dos líneas. La de `byrow` es una pregunta del cuestionario del capítulo. Transición: todos estos arreglos sabían su tamaño al escribirse.

# Arreglos que cambian de tamaño {seccion=cap5}

> El cierre del día aparta los ingresos de una cuenta y los totaliza. Informa 510 000. Los ingresos sumaban 1 660 000. Nadie digitó mal una cifra.

???
Ayer fueron cuatro ingresos; mañana pueden ser cuatrocientos. La pregunta de la sección: cómo se guarda una lista de valores cuando no se sabe cuántos van a ser.

## Cada `ReDim` pierde lo que había, salvo que lleve `Preserve` {fuente="Microsoft (2018g), Declarar una matriz dinámica; Microsoft (2019f), Remarks"}

```vba Un arreglo dinámico: paréntesis vacíos, y el tamaño después {resaltar=7,11}
Dim pagos() As Currency

ReDim pagos(1 To 2)
pagos(1) = 350000
pagos(2) = 420000

ReDim Preserve pagos(1 To 3)        ' una casilla más, conservando
Debug.Print pagos(1) & " " & pagos(2) & " " & pagos(3)
'> 350000 420000 0

ReDim pagos(1 To 3)                 ' el mismo tamaño, sin Preserve
Debug.Print pagos(1) & " " & pagos(2) & " " & pagos(3)
'> 0 0 0
```

???
Va en VBA porque `ReDim` es de VBA: Python y R no lo tienen. Un arreglo de tamaño fijo no se puede redimensionar. La casilla nueva salió en cero, y el `ReDim` sin `Preserve` dejó en cero las tres aunque el tamaño no cambió: los dos resultados son de la ejecución en Excel. `Preserve` solo permite mover el límite superior de la última dimensión. Se quitaron `Option Explicit`, `Sub` y `End Sub`. Transición: el cierre, bien escrito.

## Añadir al final: una línea en el pseudocódigo, tres pasos en VBA {columnas=1:1 fuente="Python Software Foundation (2026a), 3.1.3. Listas; R Core Team (2026), 2.1 Vectors and assignment"}

```pseudo Pseudocódigo {resaltar=4}
ingresos <- []
Para Cada valor En movimientos Hacer
    Si valor > 0 Entonces
        Agregar(ingresos, valor)
    FinSi
FinPara
Escribir Longitud(ingresos)
//> 4
```

|||

```vba VBA {resaltar=3-5}
For i = LBound(movimientos) To UBound(movimientos)
    If movimientos(i) > 0 Then
        n = n + 1
        ReDim Preserve ingresos(1 To n)
        ingresos(n) = movimientos(i)
    End If
Next i
Debug.Print n
'> 4
```

???
Siete movimientos: −800 000, 350 000, −120 000, 420 000, 380 000, −60 000 y 510 000; los cuatro ingresos suman 1 660 000. En VBA: contar uno más, agrandar con `Preserve` y guardar en la casilla nueva; `n` hace de tamaño y de índice de la última. En Python es `ingresos.append(valor)`; en R, `ingresos <- c(ingresos, valor)`. Se quitaron las declaraciones, el ciclo que totaliza y los rótulos de las escrituras; la última línea de cada bloque se abrevió. R tiene otra manera de crecer que no avisa: asignar más allá del final deja `NA` en las casillas intermedias (sección 5). Transición: ahora, la rutina que informó 510 000.

## El cierre corre sin un mensaje. ¿Qué línea falla, y qué total informa? {.pregunta tipo=E3}

```pseudo El cierre que informó 510 000
 1 movimientos <- [-800000, 350000, -120000, 420000, 380000, -60000, 510000]
 2 ingresos <- []
 3 total <- 0
 4 Para Cada valor En movimientos Hacer
 5     Si valor > 0 Entonces
 6         ingresos <- [valor]
 7     FinSi
 8 FinPara
 9 Para Cada valor En ingresos Hacer
10     total <- total + valor
11 FinPara
12 Escribir "Total de ingresos: ", total
```

::: respuesta
La **línea 6**: no añade, crea un arreglo nuevo de una casilla. Queda solo el último ingreso: 510 000.
:::

???
Es el E3 de la sección. En la lámina es la línea 6 porque se quitaron `Inicio` y `Fin`; en el material es la 7. Cada ingreso borra los anteriores. La corrección es `Agregar(ingresos, valor)`. En VBA el mismo error es `ReDim ingresos(1 To n)` sin `Preserve`: al final el arreglo tiene cuatro casillas, tres en cero y la última con 510 000. El cierre informa menos de la tercera parte de lo que entró y nada falla. Transición: la regla.

## Añadir y reemplazar se escriben parecido y hacen cosas opuestas {.idea}

En VBA la diferencia es una palabra: `Preserve`.

???
En Python, `ingresos.append(valor)` frente a `ingresos = [valor]`; en R, `c(ingresos, valor)` frente a `c(valor)`. Transición: el capítulo 6 dejó una promesa sobre la hoja.

# Del rango al arreglo {seccion=cap6}

> Dejar 100 000 valores celda por celda tardó 3,90 segundos; en un bloque, 0,053. Para liquidar los intereses del mes hay que leer el saldo y la tasa de cada crédito, calcular y devolver. Celda por celda son tres viajes por crédito.

???
Es la medición de la sección 5 del capítulo 6. Esta sección es solo de VBA: trata la hoja de Excel, y Python y R no tienen una hoja abierta de donde leer. Todo se ejecutó en un libro nuevo de Excel para Mac.

## Leer, trabajar y escribir: dos viajes a la hoja, y ninguno más {fuente="Microsoft (2025), Leer y escribir grandes bloques de datos en una sola operación"}

::: tarjetas {.paso}
### 1 · Leer
Un rango de varias celdas entrega una matriz de dos dimensiones: `datos = Range(…).Value`.
### 2 · Trabajar
Todo en memoria: se recorre la matriz leída y se llena otra. La hoja no se toca.
### 3 · Escribir
Otro viaje: `Range(…).Value = intereses`, con un arreglo que tenga la forma del rango.
:::

???
El capítulo 6 llamó viaje a cada `.Value`. La recomendación de Microsoft es reducir las transferencias entre Excel y el código. La matriz que entrega la hoja es la de la sección 4. Una celda sola es otra cosa: entrega un valor suelto, no un arreglo; una rutina que lee «el rango que haya» y pide `datos(1, 1)` falla el día en que el rango tiene una sola celda (sección 6). Transición: en código.

## La hoja entrega una matriz que empieza en 1, y recibe otra del mismo tamaño que el rango {fuente="Microsoft (2019b), Comentarios; Microsoft (2019d), Parameters"}

```vba Los intereses del mes de cinco créditos {resaltar=2,13}
' 1. Leer: un solo viaje a la hoja
datos = Range("A2").Resize(n, 3).Value
Debug.Print "Filas: de " & LBound(datos, 1) & " a " & UBound(datos, 1)
'> Filas: de 1 a 5

' 2. Trabajar: todo en memoria
ReDim intereses(1 To n, 1 To 1)
For i = 1 To n
    intereses(i, 1) = datos(i, 2) * datos(i, 3)
Next i

' 3. Escribir: otro viaje, y ninguno más
Range("D2").Resize(n, 1).Value = intereses
```

???
`datos` se declara `As Variant`, sin paréntesis: es una variable a la que la hoja le entrega un arreglo. Columna 1, el número del crédito; 2, el saldo; 3, la tasa: se cuentan desde el borde del rango leído. Ninguna página de Microsoft leída dice desde qué índice empieza esa matriz; se afirma porque se le preguntó con `LBound`. `Resize` devuelve un rango con las filas y columnas que se le indiquen; `n` sale de `CurrentRegion`. Se quitaron las declaraciones, las seis líneas que ponen la tabla en la hoja, el cálculo de `n` y tres escrituras. Transición: a contar viajes.

## Las dos dejan lo mismo en la columna D. ¿Cuántos viajes a la hoja hace cada una? {.pregunta tipo=E4 columnas=1:1}

```vba Versión A · celda por celda
For i = 2 To 6
    Cells(i, 4).Value = _
        Cells(i, 2).Value * Cells(i, 3).Value
Next i
```

|||

```vba Versión B · en bloque
datos = Range("B2:C6").Value
For i = 1 To 5
    intereses(i, 1) = datos(i, 1) * datos(i, 2)
Next i
Range("D2:D6").Value = intereses
```

::: respuesta
**A hace 15** y **B hace 2**. En A cada vuelta lee dos celdas y escribe una. B lee diez celdas, pero en un solo viaje.
:::

???
Es el comparador E4 de la sección. En Excel las dos informaron el mismo total, 760 250. Lo que se cuenta es cuántas veces se va a la hoja, no cuántas celdas se traen. Se quitaron `Sub`, las declaraciones y el ciclo que suma el total; en la versión A la asignación se partió en dos líneas con `_`, y en la B se quitó la línea que acumula el total. Transición: a escala.

## Son los viajes que haría la versión A con 40 000 créditos. La B seguiría en 2 {.dato cifra="120 000"}

Tres viajes por crédito: dos que leen y uno que escribe.

???
Son los 40 000 créditos de la macro de cartera con que abre el capítulo. Es la diferencia de tiempos que midió el capítulo 6. Transición: el paso 3 tiene una condición.

## Para escribir, el arreglo debe tener la forma del rango, aunque la columna sea una {fuente="Microsoft (2019b), Comentarios"}

| Se escribe en un rango vertical | Lo que quedó en las celdas |
|---|---|
| Un arreglo de una dimensión, con 100, 200 y 300 | 100 en las tres celdas |
| Una matriz de tres filas y una columna | 100, 200 y 300 |
| La misma matriz, en un rango de cinco celdas | La última, con un valor de error |

> Ninguno de los tres casos detuvo la rutina.

???
Es la rutina `LaFormaDelRango` de la sección 6, y una pregunta del cuestionario. Un arreglo de una dimensión se comportó como una fila: no bajó por las filas. Es lo que explica el `Dim datos(1 To 5, 1 To 1)` del capítulo 6. Del rango más largo solo se revisó la última celda; la página de Microsoft dice que las celdas que sobran reciben un valor de error. En los ejemplos de Microsoft se lee con `Value2`; el capítulo usa `Value` y no probó la diferencia. Transición: tres casos donde el arreglo es el resultado.

# Casos financieros {seccion=cap7}

> ¿Qué cambia cuando un resultado deja de ser un número y pasa a ser un arreglo que se puede volver a consultar?

???
A un analista le piden tres cosas en una mañana: cuánto vale hoy el flujo de un proyecto, cuál es el saldo de un crédito después de la segunda cuota y qué pares de cuatro activos se apartaron de su media en sentidos opuestos. Los datos de los tres casos son inventados.

## En el valor presente, el exponente es `i - 1` en pseudocódigo e `i` en Python. ¿Por qué? {.pregunta tipo=E4 columnas=1:1}

```pseudo Pseudocódigo
vpn <- 0
Para i <- 1 Hasta Longitud(flujo) Hacer
    vpn <- vpn + flujo[i] / (1 + tasa) ^ (i - 1)
FinPara
//> VPN: 796419.94
```

|||

```python Python
vpn = 0
for i in range(len(flujo)):
    vpn = vpn + flujo[i] / (1 + tasa) ** i

#> VPN: 796419.94
```

::: respuesta
El primer flujo es de hoy y no se descuenta: su exponente debe ser 0. En Python la primera casilla ya es la 0; en los otros tres es la 1.
:::

???
Es una pregunta del cuestionario del capítulo. El flujo es el de la sección 3, al 1,5 % mensual. Sumado sin descontar dejaba 860 000; su valor presente neto es 796 419,94. La posición de cada cifra dice cuántos períodos son: un flujo es un vector, y su índice es el período. Con el exponente corrido, todas las cifras quedarían descontadas un mes de más. Se quitaron la creación del flujo, la tasa y la línea que escribe; la salida se dejó junto al ciclo. Transición: el plan de pagos del capítulo 5 escribía cada fila y la olvidaba.

## Guardado en una matriz, el plan de pagos se llena una vez y se consulta muchas {columnas=3:2}

```pseudo Una fila por cuota; columnas: 1 interés, 2 abono, 3 saldo
saldo <- capital
Para k <- 1 Hasta n Hacer
    plan[k, 1] <- saldo * tasa
    plan[k, 2] <- cuota - plan[k, 1]
    saldo      <- saldo - plan[k, 2]
    plan[k, 3] <- saldo
FinPara

Escribir "Saldo tras la cuota 2: ", plan[2, 3]
//> Saldo tras la cuota 2: 1522331.27
```

|||

- El saldo tras la segunda cuota es una celda: fila 2, columna 3.
- Los intereses totales son la suma de una columna: 113 337,43.
- Ninguna de las dos preguntas recalcula nada.

???
Un crédito de 3 000 000 a cuatro cuotas al 1,5 % mensual, con la cuota fija del capítulo 5. En VBA la matriz se dimensiona con `ReDim plan(1 To n, 1 To 3)`, porque el número de filas es el plazo, que es un dato; es la matriz que la sección 6 escribiría en la hoja de un solo viaje. Se quitaron los datos, la fórmula de la cuota, la creación de la matriz y el ciclo que suma los intereses. La traza de un plan de abono constante está en la sección 7. Transición: una matriz que sale de otra.

## Una matriz que se calcula: una celda por cada par de activos

| | Andina | Brisa | Cobre | Delta |
|---|---|---|---|---|
| **Andina** | 1,91 | 1,42 | −1,67 | 0,39 |
| **Brisa** | 1,42 | 1,08 | −1,27 | 0,31 |
| **Cobre** | −1,67 | −1,27 | 1,51 | −0,33 |
| **Delta** | 0,39 | 0,31 | −0,33 | 0,25 |

> Es simétrica, y ninguna celda de la diagonal puede ser negativa: se lee del cálculo, sin saber finanzas.

???
Los datos son la rentabilidad mensual de cuatro activos inventados durante seis meses. Cada celda: mes a mes, cuánto se apartó cada activo de su propia media; se multiplican los dos apartamientos, se suman los seis productos y se divide entre los meses menos uno. A ese número se le llama covarianza. Son tres ciclos anidados; `cov`, de R, dio la misma matriz. El código en los cuatro lenguajes y el interactivo «Una matriz se lee por fila y por columna» están en la sección 7. Brisa con Cobre es `covar[2, 3]`; en Python, `covar[1][2]`. Transición: leer una celda.

## Andina con Cobre vale −1,67 y Andina con Brisa, 1,42. ¿Qué dicen esos dos signos? {.pregunta tipo=E7}

- **a.** Que Cobre perdió dinero los seis meses, y Brisa y Andina ganaron.
- **b.** Que Andina rentó 1,67 puntos menos que Cobre y 1,42 más que Brisa.
- **c.** Que Andina y Cobre se apartaron de sus medias en sentidos opuestos, y Andina y Brisa, en el mismo.
- **d.** Nada todavía: el signo depende del orden en que se escriban los dos activos.

::: respuesta
**c.** Un producto es negativo cuando un activo está por encima de su media y el otro por debajo. La celda no dice si un activo ganó o perdió.
:::

???
Es el E7 de la sección, con las opciones acortadas. La d falla porque la matriz es simétrica. Criterio del docente: lo que una celda negativa significa para quien arma un portafolio es materia de otro curso, y el material no tiene una fuente leída para afirmarlo. Seis meses de datos inventados no dicen nada sobre ningún activo real. El E8 de la sección discute si guardar dieciséis celdas o diez. Transición: el cierre.

# Cierre y práctica {seccion=eval}

## Lo que se llevan hoy {.cierre}

- La macro del promedio: `Dim cuotas(12)` tiene **trece** casillas, de la 0 a la 12, y la primera vale cero. Por eso 230 769,23.
- Casi todos los errores de hoy caben en una pregunta: **¿de dónde a dónde va este arreglo?** Se le pregunta al arreglo.
- Por índice se sabe la posición y se cambia la casilla; por elemento solo se lee.
- Una matriz se pide con fila y columna, en ese orden.
- Añadir no es reemplazar: `ReDim Preserve`.
- La hoja: leer, trabajar, escribir. Dos viajes.

???
Volver a la pregunta del principio y a las hipótesis anotadas. La pregunta del «de dónde a dónde» es el gancho de la evaluación del capítulo: una macro que totaliza una cartera y un total que no cuadra por el valor exacto de un crédito; entre la línea que declara el arreglo y la que lo recorre hay un número que no coincide.

## Para practicar: los tres interactivos y la evaluación del capítulo

- **El mismo arreglo, contado desde 1 y desde 0**, en la sección 2.
- **El acumulado de un flujo de caja, vuelta por vuelta**, en la sección 3.
- **Una matriz se lee por fila y por columna**, en la sección 7.
- Las **trazas** de las secciones 3, 5 y 7.
- **Cuestionario integrador** de diez preguntas, con puntuación automática.
- En Moodle: el cuestionario «Arreglos (arrays)».

???
Los dieciséis ejercicios del material piden interpretar: seguir un recorrido, anticipar lo que escribe una rutina, encontrar el límite o la palabra que decide un error. En los bloques de cuatro pestañas conviene mirar al menos dos. El syllabus remite a dos videos de YouTube que dicen «matrices» donde el capítulo dice «arreglos». Lo que viene: el capítulo 8, las funciones, y qué pasa cuando lo que se le pasa a una rutina es un arreglo.
