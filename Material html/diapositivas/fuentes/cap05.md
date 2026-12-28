---
modulo: ../../05_LPF_Control_Repetitivo.html
agenda: si
duracion: 90
---

<!--
  Capítulo 5 · Control repetitivo.
  El capítulo tiene 8 horas en el syllabus; se suponen 90 minutos de exposición y el resto
  de práctica con el material (las trazas, la tabla de amortización paso a paso, el panel de
  los tres ciclos, la bisección, el cuestionario y el taller evaluable). Si se reparte en
  dos sesiones, el corte natural está entre las secciones 4 y 5.

  El arco:
  · La pregunta de la clase: un cliente pagó las 36 cuotas de su crédito y al mes siguiente
    le llegó la factura de la 37. El programa llevaba meses funcionando bien. ¿Qué falló?
  · Lo que hace falta para responderla: qué variables lleva un ciclo y dónde nace cada una
    (1), el ciclo que pregunta antes de cada vuelta (2), el que pregunta después (3), el que
    lleva su propio contador y lo que cada lenguaje entiende por eso (4), un ciclo dentro de
    otro (5) y qué garantiza que un ciclo pare, y que pare a tiempo (6). La sección 7 usa
    todas las piezas en un mismo crédito.
  · La respuesta, en el cierre: el ciclo le preguntaba al saldo, y el saldo que guarda la
    máquina tras la cuota 36 no era cero sino 0,00000002, que es mayor que cero. Las cuotas
    son un dato del contrato: se cuentan con un Para.

  Quedan fuera, para el material: la tabla de los ciclos que ya se habían visto en los
  capítulos 1 y 2, el recorrido de la cartera en mora y su pregunta, las trazas guiadas, los
  dos «ordene los pasos», la pregunta de las cero vueltas, las dos versiones de la
  validación con Mientras y su E8, el `1:n` de R ejecutado, el comparador Para–Mientras, el
  panel de los tres ciclos, la traza y el flujograma de los ciclos anidados, el E3 del
  `saldo <> 0`, el E8 de contar o mirar el saldo, el saldo insoluto hacia atrás, la traza de
  la bisección, la capitalización como ciclo, el segundo E7, el emparejamiento y el glosario.
-->

## Pagó las 36 cuotas del contrato y le llegó la factura de la 37. ¿Qué falló? {.gancho etiqueta="La pregunta de hoy"}

Un crédito de 20 millones al 1,8 % mensual. El programa llevaba meses funcionando bien con créditos de 12, de 60 y de 240 cuotas. El caso es inventado.

???
Es la apertura de la sección 6 del capítulo. Preguntar qué revisarían primero: «el contador», «la condición», «la fórmula de la cuota». Anotarlas. Las dos preguntas del capítulo son cuántas vueltas da un ciclo y qué lo hace parar; aquí falló la segunda. Transición: antes de preguntar cuándo para, hay que saber qué lleva dentro un ciclo.

# Contar y acumular {seccion=cap1}

> El extracto le informó 34 053 pesos de intereses. Había ganado 217 709. El ciclo dio sus trece vueltas y sumó el interés en cada una.

???
Un plan de ahorro programado que terminó en el mes 13, con 4,1 millones en la cuenta. El defecto era una sola línea, escrita tres renglones más abajo de donde debía. La clienta y el extracto son inventados; las cifras salen del programa, ejecutado.

## Casi todo ciclo lleva una variable que cuenta y otras que acumulan {columnas=3:2}

```pseudo Ahorro programado: 300 000 al mes, al 0,9 % {resaltar=4-6}
aporte <- 300000
tasa   <- 0.009
meta   <- 4000000
saldo     <- 0
intereses <- 0
meses     <- 0
Mientras saldo < meta Hacer
    interes   <- saldo * tasa
    intereses <- intereses + interes
    saldo     <- saldo + interes + aporte
    meses     <- meses + 1
FinMientras
Escribir "Intereses ganados: ", intereses
//> Intereses ganados: 217709
```

|||

- **Contador** (`meses`): responde *cuántas veces*. Suma siempre lo mismo, casi siempre 1.
- **Acumulador** (`saldo`, `intereses`): responde *cuánto*. Su valor nuevo se calcula con el que ya tenía.
- Los tres nacen **antes** del ciclo.

???
El capítulo 2 presentó el acumulador y el 3 lo usó para conciliar una cuenta. Lo que los distingue no es si la cantidad cambia de una vuelta a otra, sino la pregunta a la que responden: un acumulador puede sumar siempre la misma cuota y sigue sumando pesos, no veces. El programa escribe también 13 meses y un saldo de 4 117 709. Se quitaron `Inicio`, `Fin`, los comentarios y esas dos escrituras. La forma del ciclo es la de la sección siguiente; aquí interesa lo que pasa dentro. Las tasas del capítulo son ilustrativas. Transición: ahora mueva una sola línea.

## La línea `intereses <- 0` bajó tres renglones: quedó dentro del ciclo. ¿Qué informa? {.pregunta tipo=E2}

```pseudo El extracto de cierre {resaltar=2}
Mientras saldo < meta Hacer
    intereses <- 0
    interes   <- saldo * tasa
    intereses <- intereses + interes
    saldo     <- saldo + interes + aporte
    meses     <- meses + 1
FinMientras
Escribir "Intereses ganados: ", intereses
```

::: respuesta
**34 053**: exactamente el interés del mes 13, el único que sobrevivió. Los meses y el saldo salen bien, y no hay ningún error.
:::

???
Pedir que lo digan sin la cifra: «el último», «cero», «lo mismo». El ciclo sí sumó en cada vuelta; solo que cada vuelta empezaba por borrar lo sumado. Y una traza de dos vueltas no lo delata: el interés del primer mes es cero, porque la cuenta está vacía, y lo que se borra es un cero. La diferencia aparece en la tercera; la traza guiada del material lo muestra con una meta de 900 000 (sección 1). Se quitaron las líneas de antes del ciclo. Transición: y el valor inicial tampoco es siempre cero.

## El valor inicial depende de la operación que lo va a actualizar

| Variable | Cómo cambia | Nace en | Por qué |
|---|---|---|---|
| Contador | `meses <- meses + 1` | 0 | No ha pasado ningún mes |
| Acumulador de suma | `intereses <- intereses + interes` | 0 | Sumar cero no cambia nada |
| Acumulador de producto | `factor <- factor * (1 + tasa)` | 1 | Si arranca en 0, vale 0 para siempre |
| Saldo de un crédito | `saldo <- saldo - abono` | El capital | Es lo que se debe antes de la primera cuota |

???
El de producto vuelve en la sección 7: llevar una tasa mensual a un año son doce multiplicaciones. Pregunta del cuestionario del capítulo: con `factor <- 0`, la tasa efectiva anual sale −100 %, sin ningún error. Un contador, además, no tiene que aumentar en todas las vueltas: dentro de una selectiva cuenta solo las que la cumplen; es el recorrido de la cartera en mora del material (sección 1). Transición: la regla que evita el defecto del extracto.

## Antes de ubicar una línea, pregunte cuántas veces tiene que ejecutarse {.idea}

Una vez: va fuera del ciclo, aunque la variable se use dentro. Una vez por dato: va dentro.

???
Una línea escrita antes del ciclo se ejecuta una vez; una escrita dentro, una vez por vuelta. Es la pregunta que decide dónde va cada instrucción, y vuelve en la sección 5 con una respuesta más. El «ordene los pasos» del cierre de recaudo la ejercita (sección 1). Transición: la forma de ciclo que ya usaron sin nombrarla.

# Mientras {seccion=cap2}

> Un acuerdo de pago: 2 350 000 en abonos de 400 000. El sistema responde seis meses, que es correcto. Nadie miró el sexto abono.

???
Cobranza condona los intereses de mora y recibe la deuda en abonos fijos. La pregunta de la sección: cuántas veces pregunta un `Mientras`, y con qué valor sale del ciclo. El caso es inventado.

## `Mientras` pregunta antes de cada vuelta, también antes de la primera {columnas=3:2}

```pseudo El acuerdo de pago {resaltar=4}
saldo <- 2350000
abono <- 400000
meses <- 0
Mientras saldo > 0 Hacer
    saldo <- saldo - abono
    meses <- meses + 1
FinMientras
Escribir "Meses: ", meses
//> Meses: 6
Escribir "Saldo final: ", saldo
//> Saldo final: -50000
```

|||

![El rombo va antes del cuerpo; la flecha que sube vuelve a la pregunta](recursos/cap05/cap2-1.svg)

???
Es un ciclo de evaluación previa: si la condición es verdadera ejecuta el cuerpo entero y vuelve a preguntar; si es falsa, salta al final. La flecha de retorno es la única forma nueva del flujograma en este capítulo. El saldo sale en −50 000: el sexto abono cobró 400 000 cuando quedaban 350 000. La condición no está mal: decide si hay otra vuelta, no cuánto se cobra en ella; el arreglo es una selectiva del capítulo 4 dentro del cuerpo. Si el saldo ya fuera cero al llegar, el cuerpo no se ejecutaría ninguna vez, y eso es lo correcto con quien no debe nada. En VBA es `Do While … Loop`. Se quitaron `Inicio`, `Fin` y el comentario. Transición: ¿cuántas veces se pregunta?

## Otro acuerdo: 1 850 000 en abonos de 500 000. ¿Cuántas veces se evalúa `saldo > 0`? {.pregunta tipo=E1}

Es el mismo ciclo, con otros datos. Diga también con qué saldo sale.

- **a.** Tres veces. **b.** Cuatro veces.
- **c.** Cinco veces. **d.** Seis veces.

::: respuesta
**c.** Cinco evaluaciones y cuatro vueltas; sale con −150 000. La primera pregunta ocurre antes de entrar, con los valores iniciales.
:::

???
Es la tabla de traza de la sección 2, vuelta pregunta; las opciones son de esta presentación. Quien responde cuatro está contando vueltas. Pedir el saldo de salida antes de mostrar la tabla. Transición: la tabla, una fila por cada vez que se pregunta.

## Una evaluación más que vueltas: cada vuelta necesita un «sí», y la salida, un «no»

| Evaluación | saldo | meses | `saldo > 0` |
|---|---|---|---|
| 1.ª | 1 850 000 | 0 | Verdadero |
| 2.ª | 1 350 000 | 1 | Verdadero |
| 3.ª | 850 000 | 2 | Verdadero |
| 4.ª | 350 000 | 3 | Verdadero |
| 5.ª | −150 000 | 4 | **Falso** |

> Contar vueltas es contar los «sí».

???
En una traza de los capítulos 3 y 4 cada línea aparecía como mucho una vez. Aquí la línea del `Mientras` vuelve a iluminarse al final de cada vuelta, y es la única que se ejecuta una vez más que las del cuerpo. Vale para todo `Mientras` que termina porque su condición se vuelve falsa. Transición: lo que el lenguaje no comprueba.

## Las tres piezas de un ciclo las escribe quien programa, y el lenguaje no las revisa {fuente="el 0 de VBA: Microsoft (2019), Observaciones"}

::: tarjetas {.paso}
### Inicialización
Antes del ciclo. Python y R se detienen si la variable no tiene valor; en VBA, `Dim` la deja en **0**, un valor que nadie eligió.
### Condición
Se evalúa antes de cada vuelta.
### Actualización
Dentro del cuerpo: alguna línea tiene que acercar la condición a ser falsa. Aquí, `saldo <- saldo - abono`.
:::

???
Pregunta del cuestionario: al pasar el acuerdo a VBA se perdió la línea que le da a `saldo` sus 2 350 000. `Option Explicit` no lo impide, porque la variable está declarada; el programa escribe «Meses: 0» sin ningún error, como si el cliente no debiera nada. Si falta la tercera pieza, la condición no cambia y, si era verdadera al entrar, el ciclo no termina: con un abono de 0, por ejemplo. Es el tema de la sección 6. Transición: ¿y si la primera vuelta es obligatoria?

# Repita…Hasta {seccion=cap3}

> Dos rutinas del mismo banco usan la misma estructura. Una pide un monto hasta que sea positivo. La otra, copiada de la primera, cobra cuotas. ¿A quién le cobró de más?

???
La primera tiene que leer al menos una vez, y lo hace bien. La segunda cobra hasta dejar el saldo en cero. El banco y sus dos rutinas son inventados.

## `Repita` entra antes de preguntar, y sale cuando la condición es verdadera {columnas=3:2}

```pseudo Pedir un monto hasta que sea positivo {resaltar=2-5}
Inicio
    Repita
        Escribir "Monto a pagar: "
        Leer monto
    Hasta monto > 0

    Escribir "Pago registrado por ", monto
Fin
```

- El cuerpo se ejecuta **al menos una vez**.
- `Hasta` dice cuándo *parar*, no cuándo *seguir*.

|||

![El rombo va después del cuerpo, y se sale por el «Sí»](recursos/cap05/cap3-1.svg)

???
Es un ciclo de evaluación posterior. El caso donde encaja sin forzar nada es validar un dato: antes de leerlo no hay nada que validar, así que la primera lectura es obligatoria. La lectura es también la actualización: es la que puede volver verdadera la condición. Pasar de `Mientras` a `Hasta` es negar la condición, y con una compuesta eso es De Morgan, del capítulo 4: `saldo > 0 Y meses < 60` pasa a `saldo <= 0 O meses >= 60`. La validación solo mira el signo. Transición: aquí los cuatro lenguajes sí se separan.

## Python no tiene un ciclo que pregunte al final: hay que construirlo {fuente="Python Software Foundation (2026), §8.2 y §8.3; Microsoft (2026), §5.4.2.6"}

| Lenguaje | Forma | Cómo sale |
|---|---|---|
| Pseudocódigo | `Repita … Hasta monto > 0` | Cuando la condición es **verdadera** |
| Python | `while True:` … `if monto > 0: break` | Un ciclo que siempre entra y un `break` |
| R | `repeat {` … `if (monto > 0) break }` | `repeat` siempre entra; la salida es un `break` |
| VBA | `Do … Loop Until monto > 0` | Existe tal cual |

> Es el único uso de `break` en el capítulo: cerrar un `Repita`.

???
En Python, el `while` prueba la condición antes de cada vuelta y el `for` recorre una secuencia: ninguno pregunta al final. En VBA, `Do … Loop` admite la condición después de `Do` o después de `Loop`, con `While` o con `Until`: las cuatro combinaciones. El pseudocódigo del capítulo no usa salidas a mitad del cuerpo; es una decisión del curso, para que «cuándo para» se lea en la condición. Transición: la rutina copiada.

## El cobro de cuotas, con `Mientras` y con `Repita`. ¿Dan siempre lo mismo? {.pregunta tipo=E4 columnas=1:1}

```pseudo Versión A · Mientras
cobrado <- 0
k <- 0
Mientras saldo > 0 Y k < n Hacer
    saldo   <- saldo - cuota
    cobrado <- cobrado + cuota
    k       <- k + 1
FinMientras
Escribir cobrado
```

|||

```pseudo Versión B · Repita…Hasta
cobrado <- 0
k <- 0
Repita
    saldo   <- saldo - cuota
    cobrado <- cobrado + cuota
    k       <- k + 1
Hasta saldo <= 0 O k >= n
Escribir cobrado
```

::: respuesta
No. Con el saldo ya en cero, o sin cuotas pendientes (`n` = 0), la **A** no cobra nada y la **B** cobra una cuota que nadie debe.
:::

???
Es el comparador E4 de la sección; `n` es cuántas cuotas quedan. La negación está bien hecha: lo contrario de «saldo > 0 Y k < n» es «saldo <= 0 O k >= n», con el conector cambiado. Con saldo positivo y al menos una cuota pendiente dan exactamente las mismas vueltas. Lo que cambia es el momento de la primera pregunta. La B no da siempre una vuelta más: solo la da cuando la A no da ninguna. Es la rutina de la apertura de la sección: le cobró a los clientes a paz y salvo. Transición: el criterio.

## Primera vuelta obligatoria: `Repita`. Cero vueltas puede ser lo correcto: `Mientras` {.idea}

Un crédito a paz y salvo no debe ninguna cuota: el cobro tiene que poder no ejecutarse.

???
Es el criterio del E8 de la sección. Para validar un dato la estructura dice lo mismo que el problema: leer al menos una vez. El material compara además las dos versiones de la validación con `Mientras` (dos lecturas, o un valor inicial falso) y el riesgo de cada una. Transición: en estas dos secciones, cuántas vueltas da el ciclo depende de lo que pase dentro. ¿Y cuando se sabe desde la firma?

# Para {seccion=cap4}

> Al pasar la macro a Python, un analista tradujo `For k = 1 To 12` como `range(1, 12)`. El cliente pagó once cuotas y recibió su paz y salvo.

???
Un crédito de libre inversión de 10 millones al 1,5 % mensual a doce cuotas. El banco dejó de recaudar la cuota doce: 916 799,93. La pregunta de la sección: si el número de vueltas se sabe desde la firma, ¿cómo puede un ciclo dar una de menos? El caso es inventado.

## Un `Para` es un `Mientras` con tres piezas que usted no escribe {columnas=3:2}

```pseudo Plan de pagos: 10 000 000 al 1,5 % en 12 cuotas {resaltar=7}
capital <- 10000000
tasa    <- 0.015
n       <- 12
cuota <- capital * tasa / (1 - (1 + tasa) ^ (-n))
saldo          <- capital
totalIntereses <- 0
Para k <- 1 Hasta n Hacer
    interes        <- saldo * tasa
    abono          <- cuota - interes
    saldo          <- saldo - abono
    totalIntereses <- totalIntereses + interes
    Escribir k, interes, abono, saldo
FinPara
```

|||

- El ciclo **inicia** `k` en 1, lo **compara** con el tope antes de cada vuelta y lo **aumenta** al final.
- Las vueltas se leen en la primera línea: doce.
- Si `n` vale 0, no da ninguna.

???
`k` es la variable de control. Conviene cuando el número de vueltas se conoce antes de entrar; cuando depende de lo que pasa dentro, la forma es `Mientras` o `Repita`. En pseudocódigo, por convención, el cuerpo no toca el contador. La cuota fija sale de una fórmula que el capítulo toma como dada: el capítulo 8 la convierte en función; no se redondea. Cada fila repite tres cálculos con el saldo que dejó la anterior: el interés del mes, el abono y el saldo nuevo. Se quitaron `Inicio`, `Fin`, los comentarios y las escrituras de la cuota (916 799,93) y del total de intereses. El flujograma del material dibuja las tres piezas con borde discontinuo (sección 4). Transición: lo que escribe.

## Doce vueltas, una por cuota, y el ciclo no mira el saldo en ningún momento

| k | interes | abono | saldo |
|---|---|---|---|
| 1 | 150 000,00 | 766 799,93 | 9 233 200,07 |
| 2 | 138 498,00 | 778 301,93 | 8 454 898,14 |
| 3 | 126 823,47 | 789 976,46 | 7 664 921,69 |
| … | … | … | … |
| 11 | 26 897,31 | 889 902,62 | 903 251,16 |
| 12 | 13 548,77 | 903 251,16 | **−0,00** |

> El saldo que guardó la máquina no es cero: es −7,5 × 10⁻⁸. Aquí no hace daño, porque el ciclo no lo mira.

???
El interés baja y el abono sube, porque la cuota es siempre la misma y cada mes el interés se cobra sobre un saldo menor. Los intereses suman 1 001 599,15. La última fila sale con −0.00 en pseudocódigo, Python y R: un residuo de punto flotante, como los del capítulo 1; en VBA, `Format` escribe 0.00, sin el signo. Dejar dicho el residuo: es la pieza que falta para la pregunta de hoy. Transición: y el mismo ciclo, sin cambiarle una línea.

## Son las filas de la tabla de un crédito de vivienda a veinte años, y nadie las escribió {.dato cifra="240"}

150 millones al 1,1 % mensual: 240 cuotas de 1 778 778,87. Las escribe el mismo ciclo; solo cambian el capital, la tasa y `n`.

???
Es la tabla que prometieron los capítulos 3 y 4. Si el ciclo diera una vuelta de menos, quedarían 1 759 425,20 sin cobrar; con una de más, cobraría una cuota que nadie debe. El interactivo «La tabla que nadie escribió» la construye de a una vuelta, de a doce o hasta la 240 (sección 4). El crédito es inventado. Transición: pero «de 1 hasta n» no se escribe igual en los cuatro lenguajes.

## Con `n = 1`, ¿cuáles de estos ciclos no dan ninguna vuelta? {.pregunta tipo=E2}

- **a.** Python: `for k in range(1, n + 1):`
- **b.** Python: `for k in range(1, n):`
- **c.** VBA: `For k = 1 To n - 1`
- **d.** R: `for (k in 1:(n - 1))`

::: respuesta
**b** y **c**. La **a** da una vuelta. La **d** da **dos**: en R, `1:0` no es una secuencia vacía, es `c(1, 0)`.
:::

???
Tiene dos respuestas correctas; avisarlo. `range(1, 1)` está vacío, porque el segundo número es el primero que no se usa; `For k = 1 To 0` no entra, porque VBA compara antes de la primera vuelta. El mismo «hasta n − 1» da cero vueltas en VBA y dos en R, sin ningún aviso. Transición: la razón de fondo es una sola.

## VBA compara un contador con un tope; Python y R recorren una secuencia {fuente="Microsoft (2018b), Sintaxis y Comentarios; Python Software Foundation (2026), §8.3; R Core Team (2026), §3.2.5"}

| Lenguaje | Forma | ¿Incluye el tope? | Con `n = 0` |
|---|---|---|---|
| Pseudocódigo | `Para k <- 1 Hasta n` | Sí | 0 vueltas |
| Python | `for k in range(1, n + 1):` | **No**: `range(1, n)` da n − 1 | 0 vueltas |
| R | `for (k in 1:n)` | Sí | **2 vueltas**. Con `seq_len(n)`, 0 |
| VBA | `For k = 1 To n … Next k` | Sí | 0 vueltas |

> Ninguna de las diferencias da un error: dan otro número.

???
La fila del pseudocódigo es convención del curso; las demás se ejecutaron para el capítulo, la de VBA en Excel. Es el error de la apertura de la sección: `range(1, 12)` da once. En R la forma segura es `seq_len(n)`; un crédito al día, con cero cuotas pendientes, entra dos veces al ciclo de cobro con `1:n`: cobra la cuota 1 y la cuota 0. Tercera diferencia, que la tabla no trae: en VBA, un `k = k + 1` dentro del cuerpo cuenta, y el ciclo cobra una cuota de cada dos; en Python y en R la vuelta siguiente toma el valor que sigue en la secuencia. El panel «El mismo cobro, tres ciclos» permite probarlo (sección 4). Transición: y sin `Para`, las tres piezas hay que casarlas a mano.

## El mismo plan, con un `Mientras`. Corre sin errores y no es el que se firmó. ¿Qué línea? {.pregunta tipo=E3}

```pseudo Doce cuotas de 916 799,93
1  saldo <- capital
2  k     <- 1
3  Mientras k < n Hacer
4      interes <- saldo * tasa
5      abono   <- cuota - interes
6      saldo   <- saldo - abono
7      Escribir k, interes, abono, saldo
8      k <- k + 1
9  FinMientras
```

::: respuesta
La **3**: una vuelta de menos. La tabla sale con once filas y deja 903 251,16 de saldo que nadie cobra. El arreglo es `k <= n`.
:::

???
Es el E3 de la sección. Las tres piezas están y cada una parece bien por separado: arranca en 1, aumenta al final y se compara con `n`. Lo que no casa es el conjunto: cuando `k` llega a 12, `12 < 12` es falso. Es un error de frontera. El saldo que queda no es una cuota entera sino su parte de capital; el banco deja de recaudar 916 799,93. Arrancar en 0 también daría doce vueltas, pero numeraría las cuotas de 0 a 11. Y el `<` no es siempre el defecto: con el contador en 0 y el aumento al principio del cuerpo, `k < n` es lo correcto; es el comparador de la sección 4. En el material el bloque lleva `Inicio`, el comentario y los datos, y la línea del error es la 9; aquí, numerado y sin ellos, es la 3. Transición: las tres formas, juntas.

## Las tres formas pueden cobrar las mismas cuotas; las separa lo que garantizan

| Forma | Pregunta | Vueltas, como mínimo | Conviene cuando |
|---|---|---|---|
| `Mientras` | Antes de cada vuelta | 0 | Las vueltas dependen de lo que pase dentro |
| `Repita…Hasta` | Después de cada vuelta | 1 | La primera vuelta es obligatoria |
| `Para` | Antes: si queda alguna por dar | 0 | Las vueltas se saben al entrar |

???
En R, el mínimo de cero del `Para` solo vale con `seq_len(n)`. Es el resumen de las secciones 2, 3 y 4. Si la sesión se parte en dos, el corte natural está aquí. Transición: ¿y si un ciclo va dentro de otro?

# Ciclos anidados {seccion=cap5}

> El simulador compara el mismo crédito a uno, dos y tres años. Para tres años informaba 5 998 246 de intereses: casi el doble de los 3 014 862 reales.

???
Para un año informaba 1 001 599, los mismos del plan de pagos de la sección 4. La pregunta de la sección: cuando un ciclo va dentro de otro, qué tiene que volver a empezar cada vez, y qué no. El simulador es inventado.

## El ciclo de dentro da todas sus vueltas en cada vuelta del de fuera

```pseudo El simulador de plazos {resaltar=4-8}
capital <- 10000000
tasa    <- 0.015
Para anios <- 1 Hasta 3 Hacer
    n         <- 12 * anios
    cuota     <- capital * tasa / (1 - (1 + tasa) ^ (-n))
    saldo     <- capital
    intereses <- 0
    Para k <- 1 Hasta n Hacer
        interes   <- saldo * tasa
        abono     <- cuota - interes
        saldo     <- saldo - abono
        intereses <- intereses + interes
    FinPara
    Escribir n, " cuotas de ", cuota, ": intereses ", intereses
FinPara
```

???
No es una estructura nueva: el cuerpo de un ciclo admite cualquier instrucción, y un ciclo es una instrucción más. Es el plan de pagos de la sección 4, metido dentro de otro ciclo que recorre los plazos. Escribe: 12 cuotas de 916 799,93, intereses 1 001 599,15; 24 de 499 241,02, intereses 1 981 784,47; 36 de 361 523,96, intereses 3 014 862,39. El de dentro no da siempre las mismas vueltas, porque su tope lo calcula el de fuera. Se quitaron `Inicio`, `Fin`, el comentario y las salidas. Transición: ¿cuántas veces se ejecuta cada línea?

## Con dos ciclos, «cuántas veces se ejecuta» tiene tres respuestas

| Dónde está la línea | Cuántas veces | En el simulador |
|---|---|---|
| Antes de los dos ciclos | Una | `capital` y `tasa` |
| En el de fuera, no en el de dentro | Una por vuelta del de fuera | `n`, `cuota`, `saldo <- capital`, `intereses <- 0`: **3** |
| En el de dentro | Una por vuelta del de dentro | Las cuatro del cuerpo: **72** |

> 72 = 12 + 24 + 36. Lo que depende del plazo se vuelve a calcular cada vez que cambia el plazo.

???
Cuando el de dentro da siempre las mismas vueltas, la última fila es una multiplicación: dos créditos de tres cuotas son seis. Aquí es una suma. La fila del medio es la que la sección necesita. Pregunta del cuestionario: cinco créditos con 3, 0, 4, 1 y 2 cuotas pendientes; la inicialización del subtotal se ejecuta cinco veces y la suma, diez. Transición: el simulador de la apertura.

## La línea `intereses <- 0` quedó antes de los dos ciclos. ¿Qué plazo sale bien? {.pregunta tipo=E3}

Diga también qué informa el simulador para los otros dos plazos.

- **a.** Ninguno. **b.** Solo el de un año.
- **c.** Solo el de tres años. **d.** Los tres: la línea sigue estando antes de usarse.

::: respuesta
**b.** El de dos años informa los intereses de uno más los de dos: 2 983 383,62. El de tres, la suma de los tres: 5 998 246,01.
:::

???
Las opciones son de esta presentación; el programa y sus cifras están en la sección 5. Una prueba con el plazo de un año no encuentra nada. Es el espejo de la sección 1: allá el acumulador nacía dentro del ciclo y cada vuelta borraba lo sumado; aquí nace fuera de los dos y no se borra nunca. Es el mismo defecto: la inicialización escrita en un nivel que no es el suyo. La regla, con una respuesta más: cada inicialización va justo antes del ciclo que acumula su variable. `saldo <- capital` tiene el mismo sitio. La traza guiada de dos créditos y tres cuotas muestra cómo el de dentro vuelve a empezar (sección 5). Transición: ya sabemos contar vueltas. Falta la otra pregunta.

# Cuándo para {seccion=cap6}

> Es el crédito de la apertura. El programa cobraba cuotas mientras quedara saldo. ¿Y si el saldo que guarda la máquina no es el del contrato?

???
El capítulo 2 puso la finitud entre las propiedades de un algoritmo. En un programa se juzga mirando sus ciclos, que son lo único que repite. Un ciclo que no termina es un ciclo infinito.

## Para saber si un ciclo termina, tres preguntas a la variable de su condición

::: tarjetas {.paso}
### ¿Alguna línea del cuerpo la cambia?
Si ninguna la cambia, la condición da en cada vuelta lo mismo que en la primera.
### ¿Siempre hacia la salida?
`saldo <- saldo - abono`: solo si el abono es positivo. Con 0 no se mueve; con un negativo, se aleja.
### ¿Puede pasar de largo?
Con `saldo > 0`, no. Con `saldo <> 0`, **sí**.
:::

???
Con el acuerdo de pago de la sección 2. Las dos primeras miran la actualización; la última mira la condición, y es la que menos se ve. Un `Para` que avanza de uno en uno responde por su cuenta las tres: el contador cambia en cada vuelta, siempre hacia el tope, y sale cuando lo pasa, no cuando lo iguala. Salvedades de VBA: tocar el contador en el cuerpo, o un `Step 0`. Transición: la tercera pregunta, con números.

## La salida de `saldo <> 0` es un punto, y el saldo lo salta

| Vuelta | saldo al terminarla | ¿`saldo > 0`? | ¿`saldo <> 0`? |
|---|---|---|---|
| Antes | 2 350 000 | Verdadero | Verdadero |
| 4 | 750 000 | Verdadero | Verdadero |
| 5 | 350 000 | Verdadero | Verdadero |
| 6 | −50 000 | **Falso**: para | Verdadero |
| 7 | −450 000 | — | Verdadero |
| … | Sigue bajando | — | Verdadero, siempre |

???
400 000 no cabe un número exacto de veces en 2 350 000: el saldo pasa de 350 000 a −50 000 sin tocar el cero. La salida de `saldo > 0` es el cero y todo lo que queda por debajo, y no hay forma de saltarla. El E3 de la sección lleva esto al plan de pagos: con `saldo <> 0`, el plan de doce cuotas no para, porque su residuo no es cero; en VBA se detiene con el error 6 al desbordarse el `Integer`, después de 32 767 cuotas. Faltan las filas 1 a 3. Transición: entonces, con `saldo > 0`, ¿el plan de pagos está a salvo?

## 20 millones al 1,8 % en 36 cuotas, cobrando mientras quede saldo. ¿Cuántas cobra? {.pregunta tipo=E2}

```pseudo El plan de la apertura {resaltar=3}
saldo <- capital
k     <- 0
Mientras saldo > 0 Hacer
    k       <- k + 1
    interes <- saldo * tasa
    abono   <- cuota - interes
    saldo   <- saldo - abono
FinMientras
Escribir "Cuotas cobradas: ", k
```

::: respuesta
**37.** Tras la cuota 36 el saldo es 0,0000000200: dos cienmillonésimas de peso, pero positivas. El saldo final es −759 676,64.
:::

???
Es la respuesta a la pregunta de hoy; recordar el −7,5 × 10⁻⁸ de la tabla de doce filas y dejar que la encuentren. Con fracciones exactas, la última cuota deja el saldo en cero; en la aritmética de la máquina deja un residuo. Sobre un saldo así el interés es prácticamente cero, toda la cuota se va a abono y el saldo termina en menos una cuota. La cuota es 759 676,64, sin redondear. Se quitaron los datos, el cálculo de la cuota, la selectiva que escribe el saldo tras la cuota 36 y la escritura del saldo final. Transición: ¿por qué llevaba meses funcionando?

## El signo del residuo decide, y nadie lo elige

| Crédito | Tasa | Cuotas | Vueltas con `saldo > 0` | Saldo tras la última |
|---|---|---|---|---|
| 10 000 000 | 1,5 % | 12 | 12 | −7,5 × 10⁻⁸ |
| 20 000 000 | 1,8 % | 36 | **37** | **+2,0 × 10⁻⁸** |
| 80 000 000 | 1,2 % | 240 | 240 | −2,0 × 10⁻⁷ |
| 5 000 000 | 2 % | 24 | **25** | **+5,4 × 10⁻⁹** |
| 150 000 000 | 1,1 % | 240 | 240 | −3,6 × 10⁻⁶ |
| 30 000 000 | 1,45 % | 60 | 60 | −1,2 × 10⁻⁷ |

???
El mismo programa, cambiando solo los datos; ejecutado en Python, en R y, con VBA, en Excel. Cuando el residuo es negativo, la condición da falso y el ciclo para a tiempo; cuando es positivo, cobra una cuota más, y completa. Cuatro de los seis dan sus vueltas exactas: quien pruebe con ellos no encuentra nada. Depende de cómo se redondea el último bit en cada operación. Ni siquiera es una propiedad del crédito: escribir el saldo nuevo como `saldo + saldo * tasa - cuota` le cambia el signo al de 150 millones, que pasa a dar 241 vueltas. Transición: la cifra de hoy.

## Son los pesos de saldo que quedaron tras la cuota 36, y bastaron para facturar la 37 {.dato cifra="0,00000002"}

El contrato decía cero. La máquina guardó otra cosa, y el ciclo le preguntó a la máquina.

???
Es el punto flotante del capítulo 1, que esta vez no cambia un centavo sino una vuelta. Transición: entonces, ¿a quién se le pregunta?

## Lo que se sabe desde la firma se cuenta; no se le pregunta a un saldo en punto flotante {.idea}

El número de cuotas es un dato del contrato: un `Para` da exactamente `n` vueltas, con cualquier tasa y en cualquier máquina.

???
Es el E8 de la sección. Un programa cuyo número de vueltas depende del último bit de una cuenta es muy difícil de auditar. Un ciclo de cobro sí se controla por el saldo cuando el número de pagos no se conoce al entrar: el acuerdo de pago, un crédito con abonos extraordinarios. Los cuidados entonces son cuatro: `saldo > 0` y nunca `<> 0`; ajustar el último abono a lo que se debe; validar que el abono sea positivo; y llevar los montos en centavos enteros o en `Currency`. Transición: y hay ciclos a los que el final se lo marca un dato.

## El cajero digita 250 000, 400 000, 150 000 y un −1 para cerrar. ¿Qué muestra? {.pregunta tipo=E2 columnas=3:2}

```pseudo El cierre de caja, con Repita
total    <- 0
cantidad <- 0
Repita
    Escribir "Monto del pago (-1 para terminar): "
    Leer monto
    total    <- total + monto
    cantidad <- cantidad + 1
Hasta monto = -1
Escribir cantidad, " pagos por ", total
```

|||

- **a.** 4 pagos por 799 999
- **b.** 3 pagos por 800 000
- **c.** 4 pagos por 800 000
- **d.** Nada: no termina.

::: respuesta
**a.** El −1 se lee, se suma y se cuenta; solo después se pregunta. Cuatro pagos para tres recibos, y un peso menos.
:::

???
A ese −1 se le llama centinela: un valor que ningún dato real puede tomar, que marca que no hay más. El ciclo lo lee, pero no debe procesarlo. El `Repita` pregunta al final de la vuelta, después de sumar y de contar. Se quitaron `Inicio`, `Fin` y el comentario. Transición: la pregunta tiene que ir en medio.

## Lectura adelantada: la pregunta queda entre leer el dato y procesarlo

```pseudo El cierre de caja, con lectura adelantada {resaltar=3-4,8}
total    <- 0
cantidad <- 0
Escribir "Monto del pago (-1 para terminar): "
Leer monto
Mientras monto <> -1 Hacer
    total    <- total + monto
    cantidad <- cantidad + 1
    Escribir "Monto del pago (-1 para terminar): "
    Leer monto
FinMientras
Escribir cantidad, " pagos por ", total
```

Con los mismos datos escribe 3 pagos por 800 000. Y si el primer dato ya es el −1, 0 pagos por 0.

???
El primer dato se lee antes del ciclo y los siguientes al final del cuerpo. Es el `Mientras` con dos lecturas de la sección 3, que allí perdía frente al `Repita` y aquí es el que sirve: aquí el cuerpo lee y además suma. La condición usa `<>` y esta vez no hay salida que saltar: `monto` no se acerca al −1 vuelta a vuelta, recibe lo que se digita, y un −1 digitado se guarda exacto. Lo que cambia es de quién depende la finitud: si nadie digita el centinela, el ciclo no termina. En una lista de ajustes contables, donde hay negativos, un −1 podría ser un dato; es una pregunta del cuestionario. Se quitaron `Inicio`, `Fin` y el comentario. Transición: las maneras de parar, juntas.

## Cuatro maneras de que un ciclo sepa cuándo parar, y la trampa de cada una

| Para cuando… | Ejemplo | La trampa |
|---|---|---|
| El contador llega al tope | La tabla de amortización, con `Para` | `1:n` con n = 0 en R; tocar el contador en VBA |
| Un valor calculado cruza un límite | El acuerdo de pago, `saldo > 0` | `<> 0`, que se salta; un residuo, que da una vuelta de más |
| Llega un dato que marca el final | El cierre de caja, con centinela | Procesar el centinela como un dato |
| El resultado ya es lo bastante preciso | La TIR por bisección | Pedir más precisión de la que la máquina distingue |

???
Tres ya se vieron; la cuarta llega ahora. Es el caso con que el capítulo 2 ilustró la falta de finitud, un cálculo de TIR que no converge y deja el cierre diario bloqueado, escrito para que sí termine. Transición: un mismo crédito, con todas las piezas.

# Casos financieros {seccion=cap7}

> Con cuatro cuotas pagadas, pide el saldo para cancelar y le dicen 6 863 095,58. Él había restado y le daba 6 332 800,28. Y sigue convencido de que el crédito le cuesta el 1,5 % al mes.

???
Es el crédito de la sección 4: 10 millones al 1,5 % mensual, doce cuotas de 916 799,93. El banco le descontó 300 000 de comisión al desembolsar: recibió 9 700 000. Las dos cifras del cliente están mal. El caso es inventado.

## El saldo para cancelar sale del ciclo de la tabla, con otro tope {columnas=3:2}

```pseudo Cuánto debe hoy, con 4 cuotas pagadas {resaltar=4}
pagadas   <- 4
saldo     <- capital
intereses <- 0
Para k <- 1 Hasta pagadas Hacer
    interes   <- saldo * tasa
    abono     <- cuota - interes
    saldo     <- saldo - abono
    intereses <- intereses + interes
FinPara
Escribir "Saldo para cancelar: ", saldo
//> Saldo para cancelar: 6863095.58
Escribir "Intereses ya pagados: ", intereses
//> Intereses ya pagados: 530295.30
```

|||

- La resta del cliente: 10 000 000 − 4 × 916 799,93 = 6 332 800,28.
- Supone que cada cuota baja la deuda en la cuota entera.
- La diferencia son los **530 295,30** de intereses: solo el abono baja la deuda.

???
Es el saldo insoluto: lo que todavía debe de capital después de pagar cierto número de cuotas. El programa del material lo calcula además hacia atrás: suma el valor presente de las ocho cuotas que faltan, `cuota / (1 + tasa) ^ j`, y da la misma cifra (sección 7). En el crédito de vivienda, a los diez años, la mitad del plazo, todavía se debe el 78,8 % de lo prestado. Se quitaron los datos, el cálculo de la cuota, los comentarios y el ciclo hacia atrás. En R, los ciclos van con `seq_len`: con un crédito recién desembolsado, `pagadas` vale 0. Transición: la cifra de los intereses se presta a lecturas equivocadas.

## El plan suma 1 001 599,15 de intereses sobre 10 millones al 1,5 % mensual. ¿Qué dicen? {.pregunta tipo=E7}

- **a.** Que el crédito costó el 10 % anual, menos que 1,5 % por doce.
- **b.** Que el banco cobró de menos: debían ser 1 800 000.
- **c.** Que de cada cuota, 83 466,60 son intereses y el resto abona a la deuda.
- **d.** Que se cobró el 1,5 % de lo que se debía cada mes, y la deuda bajaba.

::: respuesta
**d.** Dividir los intereses por el capital no da la tasa: con otro plazo sería otra cifra, con la misma tasa.
:::

???
Es el E7 de la sección; las opciones se acortaron: la **b** sale de cobrar el 1,5 % de 10 millones durante doce meses, y la **d** añade que por eso suman el 10 % del capital. En promedio el cliente debió 5 564 439,72 durante el año, y el 18 % de eso son justo los 1 001 599,15. El interés no se reparte en partes iguales: la primera cuota lleva 150 000 y la última, 13 548,77; lo que es igual en todas es la cuota. Transición: la otra cifra del cliente es la tasa.

## La TIR no se despeja: se busca, con un `Para` dentro de un `Mientras` {columnas=3:2}

```pseudo La bisección {resaltar=4}
bajo <- 0
alto <- 0.10
vueltas <- 0
Mientras alto - bajo >= 0.000001 Hacer
    medio <- (bajo + alto) / 2
    vpn <- -recibido
    Para k <- 1 Hasta n Hacer
        vpn <- vpn + cuota / (1 + medio) ^ k
    FinPara
    Si vpn > 0 Entonces
        bajo <- medio
    Sino
        alto <- medio
    FinSi
    vueltas <- vueltas + 1
FinMientras
```

|||

- Recibió 9 700 000 y paga las mismas doce cuotas.
- Cada vuelta prueba la tasa del medio y se queda con la mitad donde el VPN cambia de signo.
- Para en **17 vueltas**: TIR de **1,9924 %** mensual.

???
La TIR es la tasa a la que las doce cuotas, traídas a hoy, valen lo que el cliente recibió. El VPN es eso menos lo recibido: positivo si la tasa probada es baja, negativo si es alta. El capítulo 2 buscó un crédito en una cartera ordenada partiéndola por la mitad; la bisección hace lo mismo con el intervalo de tasas. El `Mientras` no cuenta vueltas: sigue mientras el intervalo mida la tolerancia o más. Con una tolerancia de 10⁻¹⁸ no para nunca, porque la máquina no distingue tasas tan cercanas. Es el bloque del interactivo de la sección 7; el programa completo trae los datos y escribe la TIR y las vueltas. Transición: la misma búsqueda, dibujada.

## El VPN baja al subir la tasa y cruza el cero una sola vez: ahí está la TIR

![El VPN del crédito con comisión, entre 0 % y 10 % mensual; la franja es el intervalo de la bisección](recursos/cap05/chart-tir-biseccion.json){alto=440}

???
Al 0 % el VPN es 1 301 599,15: las doce cuotas sin descontar menos lo recibido. Al 10 % es −3 453 207,82. La TIR está entre las dos, siempre dentro de la franja. Es la gráfica del interactivo como abre, antes de la primera vuelta; para verla angostarse, abrir el material y usar «Una vuelta» (sección 7). Primeras tres vueltas: el medio es 0,05, luego 0,025, luego 0,0125, y solo en la tercera el VPN es positivo. Transición: ¿es mucho 1,99 % frente a 1,5 %?

## Es lo que cuesta al año el crédito con la comisión. El contrato dice 19,56 % {.dato cifra="26,71 %"}

Siete puntos efectivos anuales más, por 300 000 pagados una sola vez.

???
Son las dos tasas mensuales, 1,5 % y 1,9924 %, llevadas a un año. En el material esa potencia se escribe como un ciclo de doce multiplicaciones: el acumulador de producto de la sección 1, que arranca en 1. Las cuotas están bien calculadas: la comisión no cambió la cuota, sino lo que se recibió. Transición: el cierre.

# Cierre y práctica {seccion=eval}

## Lo que se llevan hoy {.cierre}

- La cuota 37 la cobró **un residuo**: el ciclo le preguntaba al saldo, y tras la cuota 36 la máquina guardaba 0,00000002, que es mayor que cero.
- Lo que se sabe desde la firma se cuenta, con un `Para`.
- `Mientras` puede no dar ninguna vuelta; `Repita` da al menos una.
- Cada inicialización va justo antes del ciclo que acumula su variable.
- «De 1 hasta n» no significa lo mismo en los cuatro lenguajes.

???
Volver a la pregunta del principio y a lo que propusieron: el contador estaba bien, la condición no se podía saltar y la cuota era la de la fórmula. El programa no falló con cuatro de cada seis créditos, y por eso llevaba meses funcionando. Las dos preguntas del capítulo, cuántas vueltas da y qué lo hace parar, se le hacen a cada ciclo leyendo, sin ejecutar nada.

## Para practicar: el taller y la evaluación del capítulo

- **La tabla que nadie escribió** (sección 4): avance hasta la cuota 120 del crédito de vivienda y mire cuánto se debe todavía.
- **El mismo cobro, tres ciclos** (sección 4): busque el `n` con el que dejan de cobrar lo mismo.
- Las **trazas** de las secciones 1, 2, 4, 5 y 7, y la **bisección** vuelta por vuelta.
- **Cuestionario integrador** de diez preguntas, con puntuación automática.
- En Moodle: el taller «Estructuras de Control Repetitivo», el «Formato Definición y Análisis» y el juego «Millonario».

???
Los ejercicios del material no piden escribir un programa desde cero; eso es el taller evaluable que el syllabus pide subir a Moodle. El syllabus remite a la charla tutorial «Estructuras de control», videos 1, 2 y 3. Lo que viene: el capítulo 6 pone a VBA al frente; las trazas que aquí se hicieron a mano las hace allí la máquina, con el paso a paso del editor y la ventana Locales.
