---
modulo: ../../02_LPF_Algoritmos.html
agenda: si
duracion: 90
---

<!--
  Capítulo 2 · Introducción a algoritmos.
  El capítulo tiene 4 horas en el syllabus; se suponen 90 minutos de exposición y el resto
  de práctica con el material (trazas, ordenar pasos y el cuestionario final).

  El arco:
  · La pregunta de la clase: dos rutinas encuentran el mismo crédito en una cartera de 40 000.
    Una da 39 814 vueltas; la otra, doce. Si las dos aciertan, ¿qué las diferencia?
  · Lo que hace falta para responderla: qué se le exige a un procedimiento para llamarlo
    algoritmo (1), cómo se analiza antes de escribirlo (2), en qué notaciones se escribe y
    cuál se evalúa (3), con qué se escribe: variables, tipos y asignación (4), y cómo se
    cuenta lo que cuesta (5).
  · La respuesta, en el cierre: las diferencia cuántas veces repiten su trabajo, que se puede
    contar antes de ejecutar, y lo que cada una supone: la rápida solo es correcta si la
    cartera está ordenada. Primero la corrección; después, el costo.

  Quedan fuera, para el material: la letra de la norma sobre cada símbolo, el conector, la
  comparación de las cuatro representaciones resaltadas a la vez, el paso a paso de la
  memoria, la traza del acumulador de comisiones, ordenar los pasos de la liquidación, la
  nota sobre la tasa efectiva del crédito ilustrativo y el glosario.
-->

## Dos rutinas aciertan. Una da 39 814 vueltas; la otra, doce. ¿Qué las diferencia? {.gancho etiqueta="La pregunta de hoy"}

Buscan el mismo crédito en una cartera de 40 000. El caso es inventado; los conteos salen de ejecutar el código.

???
Es la apertura del capítulo. Pedir hipótesis y anotarlas en el tablero: «una está mejor programada», «una corre en mejor máquina», «una tiene un truco». No corregir ninguna: el cierre vuelve a ellas. Transición: antes de comparar dos algoritmos hay que saber qué es uno.

# Qué es un algoritmo {seccion=cap1}

> El instructivo dice: «si se paga pronto, aplique el descuento acordado». Un auxiliar entiende cinco días; el otro, quince. ¿Quién se equivocó?

???
Dos facturas iguales se pagarían por cifras distintas y la conciliación no cuadraría. La respuesta que se busca: nadie; la instrucción admitía dos lecturas. El caso es inventado.

## Un algoritmo no es un programa ni un diagrama: es la lógica que después se escribe

::: definicion [Algoritmo, en este curso]
Secuencia finita, precisa y ordenada de pasos que, a partir de cero o más entradas, produce al menos una salida y termina.
:::

- El mismo algoritmo se escribe en pseudocódigo, en Python, en R o en VBA sin dejar de ser el mismo.
- Es lo que evalúa el resultado de aprendizaje: **construir un algoritmo**, no dominar un lenguaje.

???
Leer la definición despacio y subrayar las cuatro palabras que después serán propiedades: finita, precisa, entradas, salida. Recordar el lema del curso: la lógica es la misma; el lenguaje solo cambia de acento. Transición: que un procedimiento «funcione» no lo convierte en algoritmo.

## A un procedimiento se le piden cinco cosas para llamarlo algoritmo

| Propiedad | Qué exige | Si falta |
|---|---|---|
| **Precisión** | Cada paso dice exactamente qué hacer | Dos auxiliares, dos cifras |
| **Definición** | Mismas entradas, mismo resultado | No se puede auditar ni reproducir |
| **Finitud** | Termina en un número limitado de pasos | El cierre diario queda bloqueado |
| **Entrada** | Está escrito qué datos recibe y en qué unidad | Un interés cien veces menor |
| **Salida** | Está escrito qué resultado produce | Solo se puede creer, no verificar |

???
Son los nombres que usa este curso y con los que se evalúa; otros textos las agrupan de otro modo. Los ejemplos de la tercera columna son inventados y están completos en el material (sección 1): el de la finitud es un cálculo de TIR que no converge a las once de la noche. Transición: a ver si las reconocen.

## Tres frases de instructivo que parecen un algoritmo y no lo son

::: tarjetas {.paso}
### «Revise si el cliente tiene mora considerable»
¿Cuántos días son considerables? Falla la **precisión**.
### «Repita hasta obtener un resultado razonable»
Puede no terminar nunca. Falla la **finitud**.
### «Aplique el criterio del analista senior»
Dos analistas, dos resultados. Falla la **precisión** y, con ella, la **definición**.
:::

???
Mostrar cada frase y pedir al grupo la propiedad antes de leer la respuesta de la tarjeta. Las tres frases son inventadas, del tipo que trae un instructivo. Transición: ahora dos textos completos.

## Una receta dice «sal al gusto»; un manual, «mora considerable». ¿Cuál es más peligroso? {.pregunta tipo=E8}

- **La receta:** hervir el agua, añadir la pasta, cocinar hasta que esté al dente, sal al gusto.
- **El manual de recaudo:** tome el saldo; si el cliente lleva mora considerable, aplique la política de recaudo; registre el resultado.

::: respuesta
Las dos fallan la **precisión**. A juicio de este curso, el manual es el peligroso: la receta falla a la vista; el manual, **en silencio**, con cifras que suman y cuadran.
:::

???
Dos minutos en parejas. El manual falla además la salida: «registre el resultado» no dice cuál ni dónde. Una pasta blanda se nota al primer bocado; una política aplicada de dos maneras pasa inadvertida hasta que alguien revise la cartera. Precisar cuesta una frase: «mora superior a 90 días». Transición: uno que sí cumple las cinco.

## El descuento por pronto pago cumple las cinco propiedades

```pseudo Descuento sobre una factura de $8 000 000 {resaltar=4}
Inicio
    Leer valorFactura, porcentaje    // se leen 8000000 y 3

    descuento <- valorFactura * (porcentaje / 100)
    aPagar    <- valorFactura - descuento

    Escribir "Descuento: ", descuento
    //> Descuento: 240000
    Escribir "A pagar: ", aPagar
    //> A pagar: 7760000
Fin
```

???
Recorrerlo contra la tabla: entradas declaradas, proceso sin ambigüedad, salida explícita, y termina siempre en el mismo número de pasos. Fijarse en la línea resaltada: el algoritmo divide entre 100 lo que reciba. Se quitó el comentario inicial del bloque; Python, R y VBA están en el material. Transición: ¿y si el dato llega en otra unidad?

## Alguien escribe el 3 % como `0.03` y no toca nada más. ¿Qué descuento informa? {.pregunta tipo=E2}

- **a.** $240 000: la máquina entiende que 0.03 es el 3 % y corrige sola.
- **b.** $24 000: el 0.03 se redondea a 0,3 %.
- **c.** $2 400: vuelve a dividir entre 100 y aplica el 0,03 %.
- **d.** Se detiene con un error: 0.03 no es un porcentaje válido.

::: respuesta
**c.** 8 000 000 × 0,0003 = 2 400. El algoritmo hace lo que dice, no lo que se quiso decir: un resultado perfectamente reproducible, y perfectamente equivocado.
:::

???
Votar antes de revelar. Es la propiedad de definición vista por su lado incómodo: el proceso hizo lo que dice; el dato se dio en otra unidad de la que el algoritmo espera. Por eso la propiedad de entrada pide que esté escrita la unidad. Transición: para no llegar a eso, se analiza antes de escribir.

# Entrada, proceso y salida {seccion=cap2}

> «Necesito que me saques la cuota de este crédito», dice el jefe de cartera, y se va. ¿Qué falta saber antes de escribir la primera línea?

???
Dejar que el grupo pregunte: ¿la tasa es mensual o anual?, ¿el seguro lo pone el banco o el cliente?, ¿piden la cuota o el total? Conviene preguntar antes; corregir después sale más caro.

## Tres preguntas en una hoja, antes de escribir código

::: flujo {.paso}
1. **Entrada** — ¿Qué datos hacen falta y de dónde salen?
2. **Proceso** — ¿Qué operaciones los transforman?
3. **Salida** — ¿Qué resultado se entrega y a quién?
:::

???
Es la herramienta más barata del curso, y el esqueleto del Formato Definición y Análisis que el syllabus pide como entregable en el capítulo siguiente. Transición: se aplica a un crédito.

## Lo que cambia en cada solicitud es entrada; lo que fija el banco es constante {columnas=1:1}

Un cliente solicita **$12 000 000** a **24 meses**.

- Interés simple del **1,8 % mensual** sobre el capital prestado.
- Seguro de vida deudor del **0,12 % mensual** sobre ese mismo capital.
- El total se reparte en 24 cuotas iguales.

|||

::: warn [Dos costos simétricos]
Pedirle al usuario un dato que él no decide, o enterrar en el código un número que mañana cambia y nadie encuentra.
:::

El seguro lo fija la política del banco: va escrito en el algoritmo, **con un nombre**.

???
El crédito, sus cifras y su regla de liquidación se inventaron para el capítulo: interés simple sobre el capital inicial, para que la cuenta quepa en tres líneas. No es una tasa de mercado, y el material explica cuánto cuesta en realidad ese 1,8 % (sección 2, nota ilustrativa). Preguntar cuáles de los cuatro números son entradas antes de mostrar la columna derecha. Transición: con eso se llenan las tres columnas.

## El análisis completo cabe en tres columnas

| Entrada | Proceso | Salida |
|---|---|---|
| **capital**, lo que el cliente recibe | interés = capital × tasa × plazo | **cuota** mensual, en pesos |
| **tasa**, mensual y en decimal | seguro = capital × SEGURO_MENSUAL × plazo | el **interés** y el **seguro**, para rehacer la cuenta |
| **plazo**, en meses | cuota = (capital + interés + seguro) ÷ plazo | |

> Aparte, porque no entra: la constante `SEGURO_MENSUAL = 0.0012`.

???
Notar que la entrada dice la unidad: mensual, en decimal, en meses. Es lo que faltaba en el ejercicio del 0.03. Y la salida no es solo la cuota. Transición: con las tres columnas resueltas, escribir el algoritmo es transcribir.

## Con las tres columnas resueltas, escribir el algoritmo es transcribir

```pseudo Liquidación de la cuota {resaltar=2}
Inicio
    Constante SEGURO_MENSUAL <- 0.0012    // politica del banco
    Leer capital, tasa, plazo    // se leen 12000000, 0.018 y 24

    interes <- capital * tasa * plazo
    seguro  <- capital * SEGURO_MENSUAL * plazo
    cuota   <- (capital + interes + seguro) / plazo

    Escribir "Interes total: ", interes
    //> Interes total: 5184000
    Escribir "Seguro total: ", seguro
    //> Seguro total: 345600
    Escribir "Cuota mensual: ", cuota
    //> Cuota mensual: 730400
Fin
```

???
Señalar cada columna del análisis en el código: la constante arriba y con nombre, la lectura, los tres cálculos, las tres salidas. Un algoritmo que solo devuelve 730400 obliga a confiar; uno que devuelve el interés, el seguro y la cuota permite verificar. El material cita aquí la Ley 1748 de 2014, art. 1.º, sobre informar el valor total que paga el cliente (sección 2, «La salida también se diseña»). Se quitó el comentario inicial y se acortó el de la constante. Transición: ahora lo ejecutan ustedes.

## ¿Qué valen `interes`, `cuota` y la salida después de cada instrucción? {.pregunta tipo=E1 columnas=2:3}

```pseudo La liquidación, sin el seguro
capital <- 12000000
tasa    <- 0.018
plazo   <- 24
interes <- capital * tasa * plazo
cuota   <- (capital + interes) / plazo
Escribir cuota
```

|||

| Paso | interes | cuota | Salida |
|---|---|---|---|
| 3 | ? | ? | ? |
| 4 | ? | ? | ? |
| 5 | ? | ? | ? |
| 6 | ? | ? | ? |

::: respuesta
Paso 3: **—**, **—**, **—**. Paso 4: **5184000**. Paso 5: cuota **716000**. Paso 6: sale **716000**.
:::

???
Tres minutos en papel. La regla de la traza: una asignación solo modifica la variable de la izquierda, y donde todavía no se ha asignado nada va una raya, no un cero. Python muestra el interés como 5183999.999999999, por el error de representación del capítulo 1; la tabla del material acepta las dos cifras. Los números de línea no van en el bloque: el paso es la línea. Transición: la cuota es un número; falta decir qué significa.

## Es lo que el cliente paga de más sobre los $12 000 000 que recibió {.dato cifra="46,1 %"}

24 × 730 400 = 17 529 600. De los 5 529 600 de diferencia, 5 184 000 son intereses y 345 600 son seguro.

???
Es el ejercicio de interpretación de la evaluación (E7). Interpretar no es recalcular: es traducir el número a una afirmación con sentido para quien la recibe. La trampa del ejercicio: el 46,1 % no es una tasa anual; es lo que se paga de más en 24 meses, y además incluye el seguro. El algoritmo ya entrega la diferencia separada, y por eso la salida se diseñó así. Transición: ya está la lógica; ¿en qué idioma se le muestra a cada quien?

# Cuatro representaciones {seccion=cap3}

> El comité aprueba un cambio en la liquidación y pide verlo antes de que se programe. ¿Qué se les lleva?

???
Si se les lleva código, la reunión se va en explicar qué significa cada línea. La pregunta no es cuál representación es la buena, sino con quién se va a hablar.

## El mismo algoritmo se escribe de cuatro maneras, y cada una tiene su límite

| Representación | Para qué sirve | Su límite |
|---|---|---|
| **Lenguaje natural** | Acordar qué debe hacer, con quien no programa | Admite ambigüedad |
| **Pseudocódigo** | Fijar la lógica sin atarla a una herramienta | No se ejecuta: se comprueba con la traza |
| **Diagrama de flujo** | Ver por dónde se bifurca y por dónde se repite | Crece rápido |
| **Código** | Ejecutar, medir y comprobar de verdad | Mezcla la lógica con la herramienta |

> El pseudocódigo es lo que se evalúa en este curso.

???
Es el criterio del curso. El lenguaje natural es donde nacen los «mora considerable» de la sección anterior. El RA1 pide construir un algoritmo, no programar en un lenguaje: por eso se evalúa el pseudocódigo, y Python, R y VBA acompañan. Transición: el diagrama tiene su propio alfabeto.

## Todos dibujan con los mismos símbolos, para que otro lea el diagrama sin traducción {fuente="formas según National Bureau of Standards (1973), FIPS PUB 24, §3.2 a §3.4; las convenciones son del curso"}

| Símbolo | Forma | Qué representa | En este curso |
|---|---|---|---|
| **Terminal** | Extremos redondeados | Dónde empieza y dónde termina | Un solo Inicio y un solo Fin |
| **Entrada / salida** | Paralelogramo | Un dato entra o un resultado sale | Los distingue el verbo de dentro |
| **Proceso** | Rectángulo | Una operación guarda su resultado | `interes <- capital * tasa` |
| **Decisión** | Rombo | El flujo se bifurca según una condición | Dos salidas rotuladas: Sí y No |
| **Línea de flujo** | Flecha | El orden de los pasos | Siempre con punta de flecha |

???
Dibujar cada forma en el tablero mientras se nombra: la lámina no trae los dibujos, que en el material son interactivos (sección 3, «Los símbolos del flujograma»). El sexto símbolo que usa el curso es el conector, un círculo que une dos tramos que no caben seguidos; no representa ninguna instrucción. La norma es la ANSI X3.5 de 1970, que el capítulo lee reproducida en esa publicación; qué dice la norma de cada símbolo y qué añade el curso está separado en el material. Transición: el mismo algoritmo, escrito y dibujado.

## Cada línea del pseudocódigo tiene su símbolo en el diagrama {columnas=3:2}

```pseudo Interés simple de un microcrédito
Inicio
    Leer capital, tasa, plazo    // 6000000, 0.021 y 18

    interes <- capital * tasa * plazo
    total   <- capital + interes

    Escribir "Interes: ", interes
    //> Interes: 2268000
    Escribir "Total a pagar: ", total
    //> Total a pagar: 8268000
Fin
```

|||

![El mismo algoritmo, como diagrama de flujo](recursos/cap02/cap3-1.svg)

???
Recorrerlos en paralelo, línea por símbolo: terminal, paralelogramo, dos rectángulos, paralelogramo, terminal. En el diagrama las dos salidas van en un solo símbolo, y los símbolos van más anchos que en la norma para que quepa el texto. En el material los tres paneles se resaltan a la vez al señalar un paso. El microcrédito y sus cifras son inventados; se acortó el comentario de la lectura. Transición: una comprobación rápida.

## ¿Qué símbolo lleva cada una de estas cuatro instrucciones? {.pregunta tipo=E6}

- `Leer capital, tasa`
- `interes <- capital * tasa * plazo`
- `Si mora > 90 Entonces`
- `Escribir total`

::: respuesta
Paralelogramo, rectángulo, rombo y **otra vez paralelogramo**: la entrada y la salida comparten símbolo, y las distingue el verbo.
:::

???
Es el emparejamiento de la sección 3. Que dos respuestas sean el mismo símbolo no es un descuido: con los paralelogramos vacíos no se sabría cuál es cuál. Transición: y ahora uno que está mal.

## Debe informar el interés y el total, y no lo hace bien. ¿En qué línea falla? {.pregunta tipo=E3}

```pseudo Interés simple de un microcrédito
Inicio
    // Interes simple de un microcredito
    Leer capital, tasa, plazo
    Escribir "Interes: ", interes
    interes <- capital * tasa * plazo
    total   <- capital + interes
    Escribir "Total a pagar: ", total
Fin
```

::: respuesta
Línea 4, error de **orden**: se usa una variable antes de darle valor. Python y R se detienen; VBA no: informa que el microcrédito no causa intereses.
:::

???
Un algoritmo es una secuencia ordenada, no un conjunto de instrucciones. La asimetría es lo que hay que subrayar: en Python y R el error se descubre en la primera prueba; en VBA la variable declarada vale cero y el mensaje sale. De los tres, es el único que deja pasar este error sin avisar. Transición: el error estaba en una variable; toca mirarlas de cerca.

# Variables y asignación {seccion=cap4}

> En matemáticas, x = x + 1 no tiene solución. En un algoritmo, `saldo <- saldo + cuota` es de las líneas que más se repiten. ¿Cómo hay que leerla?

???
Es la línea que suma una cuota al saldo, un día a la mora, un registro al conteo. Quien la lee como ecuación no la entiende: hay que leerla como una orden.

## Una variable es una casilla con nombre; una constante, una que nadie vuelve a tocar

::: tarjetas
### Variable
Espacio de memoria con nombre cuyo contenido **puede cambiar** durante la ejecución.

`saldo`, `interes`, `cuota`
### Constante
Espacio de memoria con nombre cuyo contenido se fija al escribir el algoritmo y **no cambia**.

`SEGURO_MENSUAL`
:::

> En Python y en R la constante la protege quien revisa el código, no la máquina.

???
La diferencia es de intención: se declara constante lo que no debe cambiar, para que quien lea lo sepa. El pseudocódigo y VBA tienen palabra para declararla, `Constante` y `Const`. En los bloques de Python y R del capítulo el nombre en mayúsculas es un acuerdo entre personas: si una línea posterior le asigna otro valor, ninguno protesta. Transición: además del nombre, la casilla tiene un tipo.

## El tipo dice qué cabe en la casilla, y elegirlo mal no siempre avisa

| Tipo | En finanzas | Si se elige mal |
|---|---|---|
| **Entero** | Plazo en meses, días de mora | Un valor con decimales pierde la parte decimal |
| **Real** | Tasas, porcentajes, factores | Con dinero, arrastra el error del capítulo 1 |
| **Moneda** | Capital, cuota, saldo | Con otro tipo, queda por decidir a mano cuándo se redondea |
| **Texto** | Nombre, cédula, código de oficina | La oficina `0045` guardada como número queda en 45 |
| **Lógico** | ¿Está en mora?, ¿tiene codeudor? | Con «SI» y «NO», «Si» ya no es igual a «SI» |

???
Es el criterio del curso, y la tabla completa está en el material (sección 4). El criterio para el texto: si no tiene sentido hacer aritmética con ello, es texto. La moneda en VBA es el tipo `Currency`, punto fijo con cuatro decimales (el material lo cita en la sección 4). Al guardar un decimal como entero, Python y R cortan y VBA redondea al más cercano. Transición: falta el verbo que llena la casilla.

## La asignación se lee en dos tiempos: evaluar la derecha, guardar en la izquierda {columnas=3:2}

```pseudo Tres aportes a un ahorro programado {resaltar=2}
saldo <- 0
saldo <- saldo + 250000     // primer aporte
saldo <- saldo + 250000     // segundo aporte
saldo <- saldo + 250000     // tercer aporte
Escribir "Saldo acumulado: ", saldo
//> Saldo acumulado: 750000
```

|||

1. Se **evalúa** la derecha con el valor que `saldo` tiene *ahora*.
2. El resultado se **guarda** en la casilla de la izquierda y borra lo que hubiera.

> La flecha tiene dirección: no es una igualdad.

???
Leer la línea resaltada en voz alta en dos tiempos: «cero más 250 000 da 250 000; guárdelo en saldo». Por eso una variable puede estar a los dos lados sin contradicción. Es el patrón del acumulador, que arranca en cero a propósito. Se quitaron las dos líneas de comentario iniciales. Transición: si asignar borra, hay que tener cuidado con el orden.

## Para intercambiar dos saldos, alguien escribe `a <- b` y después `b <- a`. ¿Cómo terminan? {.pregunta tipo=E2}

Se parte de `a = 500000` y `b = 800000`.

- **a.** a = 800 000 y b = 500 000: el intercambio funciona.
- **b.** a = 500 000 y b = 800 000: las dos instrucciones se anulan.
- **c.** a = 800 000 y b = 800 000.
- **d.** a = 500 000 y b = 500 000.

::: respuesta
**c.** La primera instrucción borra los 500 000 de `a`. El saldo de una cuenta se pierde, y ningún lenguaje avisa: las dos asignaciones son válidas.
:::

???
Votar antes de revelar. Asignar reemplaza: cuando la segunda instrucción va a leer `a`, ya no encuentra el valor original. Transición: hace falta un sitio donde el valor sobreviva.

## Copiar no es mover: la auxiliar es donde el valor sobrevive

| Paso | Instrucción | a | b | aux |
|---|---|---|---|---|
| 1 | `a <- 500000` | 500000 | — | — |
| 2 | `b <- 800000` | 500000 | 800000 | — |
| 3 | `aux <- a` | 500000 | 800000 | **500000** |
| 4 | `a <- b` | **800000** | 800000 | 500000 |
| 5 | `b <- aux` | 800000 | **500000** | 500000 |

???
Es la traza del intercambio, con la respuesta. En negrilla, la casilla que cambia en cada paso: solo una, la de la izquierda de la flecha. En el paso 3, `a` conserva su valor: es donde falla la intuición. En el material se avanza paso a paso sobre las tres casillas (sección 4, «La memoria, paso a paso»). Transición: el tipo también puede perder dinero.

## Se reparten $100 000 entre tres cuentas y el total no coincide. ¿En qué línea falla? {.pregunta tipo=E3}

```pseudo Reparto de un rendimiento
Inicio
    // Reparto de un rendimiento entre tres cuentas de ahorro
    rendimiento <- 100000
    Entero porCuenta          // declara la variable, de tipo entero
    porCuenta <- rendimiento / 3
    Escribir "Cada cuenta recibe: ", porCuenta
    Escribir "Total repartido: ", porCuenta * 3
Fin
```

::: respuesta
Línea 4, error de **tipo**. Cada cuenta recibe $33 333 y el total es $99 999: falta **un peso**.
:::

???
La decisión que provoca el fallo es el tipo elegido, no la división. Un peso parece nada; repetido en muchos repartos es una diferencia que alguien tiene que explicar. Es el mecanismo del descuadre con que abre el capítulo 1: allí el sistema recortaba decimales en cada pago; aquí los recorta el tipo. Se acortaron los espacios antes del comentario de la línea 4. Transición: ya se sabe escribir un algoritmo correcto. No basta.

# Dos algoritmos correctos {seccion=cap5}

> El cierre diario tardaba cada vez más y el equipo pidió un servidor más grande. Alguien miró el código antes de firmar la compra.

???
Es la pregunta de la apertura, con su contexto: la rutina miraba los créditos uno por uno, entre 40 000, y la cartera ya estaba ordenada por número de obligación.

## Se cuentan vueltas, no segundos: ese número no cambia con la máquina

- El reloj depende de la máquina, del día y de qué más esté corriendo.
- Las **vueltas** que da el ciclo dependen del algoritmo y del dato que se busca.
- Se pueden contar **antes** de ejecutar.

???
Avisar que los bloques que siguen usan `Para` y `Mientras`, que son del capítulo 5: hoy no hay que saber escribirlos, basta leer que repiten lo de dentro. También usan una lista de la que se pide un elemento (`cartera[i]`) y una orden para salir del ciclo. Transición: las dos rutinas de la apertura.

## A avanza uno por uno; B descarta media cartera en cada vuelta {columnas=2:3}

```pseudo A · Uno por uno
vueltas <- 0
Para i <- 1 Hasta 40000 Hacer
    vueltas <- vueltas + 1
    Si cartera[i] = buscado Entonces
        Salir
    FinSi
FinPara
Escribir vueltas
```

|||

```pseudo B · Partiendo por la mitad {resaltar=6}
vueltas <- 0
izq <- 1
der <- 40000
Mientras izq <= der Hacer
    vueltas <- vueltas + 1
    medio <- (izq + der) div 2
    Si cartera[medio] = buscado Entonces
        Salir
    FinSi
    Si cartera[medio] < buscado Entonces
        izq <- medio + 1
    Sino
        der <- medio - 1
    FinSi
FinMientras
```

???
Leer A primero: empieza por el primero y avanza. Después B: mira el del medio; si el buscado es mayor, descarta de golpe la mitad de abajo; si es menor, la de arriba; y repite. En los dos bloques se quitó el comentario inicial; en B, además, la última línea (`Escribir vueltas`), que es la misma de A, y las dos decisiones van una tras otra, como en el bloque principal de la sección, y no anidadas: hace lo mismo. Transición: ¿cuántas vueltas da cada una para el crédito 39 814?

## Son las vueltas que da B para encontrar el crédito 39 814. A da 39 814 {.dato cifra="12"}

A da tantas vueltas como la posición del crédito. B nunca da más de 16 en esta cartera: 40 000 no llega a 2¹⁶ = 65 536.

???
Los conteos salen de ejecutar el bloque del material en los cuatro lenguajes. Preguntar por el crédito 2 500 (es del cuestionario): A da 2 500 vueltas y B, 4. A cuesta según dónde esté el dato: una vuelta si es el primero, 40 000 si es el último. Se cuentan vueltas y no comparaciones, porque B hace hasta dos comparaciones por vuelta. Transición: entonces, ¿siempre B?

## ¿Las dos versiones encuentran siempre el mismo crédito? {.pregunta tipo=E4}

- **a.** Sí, siempre y en cualquier caso: son equivalentes sin condiciones.
- **b.** Sí, pero solo mientras la cartera esté ordenada.
- **c.** Solo cuando el crédito buscado está en la primera mitad.
- **d.** No: B puede saltarse el registro incluso con la cartera ordenada.

::: respuesta
**b.** B descarta media lista sin mirarla, y eso solo vale si el orden garantiza que el dato no estaba ahí. En la lista 5, 1, 4, 2, 3 busca el 5 y no lo halla.
:::

???
Es el comparador de la sección 5. Sobre una lista desordenada B no es peor: es incorrecto. A no supone nada y por eso funciona siempre, aunque cueste más. Hacer la traza del 5 en el tablero: mira el 4, descarta la mitad de abajo, mira el 2, luego el 3, y termina sin encontrarlo. Transición: con eso claro, la cuenta que se lleva al comité.

## El cierre hace 5 000 búsquedas como esa. ¿Qué se le dice al comité? {.pregunta tipo=E7}

- **a.** B es preferible porque ocupa menos memoria: carga 12 registros en vez de 39 814.
- **b.** La diferencia desaparece con un servidor más rápido.
- **c.** B entrega un resultado más preciso: menos pasos en los que equivocarse.
- **d.** Cambiar de algoritmo lleva el cierre de unos 199 millones de vueltas a 60 000, sin comprar un solo equipo.

::: respuesta
**d.** 5 000 × 39 814 = 199 070 000 frente a 5 000 × 12 = 60 000. El argumento que le sirve a un comité es que el ahorro no pide inversión.
:::

???
Interpretar es traducir la cifra a una decisión de negocio. Una máquina mejor hace cada vuelta más rápido, pero no reduce las vueltas. La cuenta vale con el supuesto del enunciado: 39 814 es casi lo peor que le puede pasar a A, y 12 no es lo peor de B, que puede llegar a 16. Las 5 000 búsquedas son inventadas.

## Ante un algoritmo rápido, pregunte primero qué está suponiendo {.idea}

En este curso la corrección va primero. Elegir entre dos algoritmos no es elegir el más rápido: es verificar antes si su suposición se cumple.

???
Es el destacado de la sección 5. Eficiencia y corrección son dos propiedades independientes: que uno sea más lento no significa que tenga un error, y que uno sea más rápido no lo hace preferible sin más.

# Cierre y práctica {seccion=eval}

## Lo que se llevan hoy {.cierre}

- Las dos rutinas se diferencian en **cuántas veces repiten su trabajo**, y eso se cuenta antes de ejecutar.
- La rápida supone que la cartera está **ordenada**: primero la corrección, después el costo.
- Un algoritmo es preciso, definido y finito, y dice qué entra y qué sale.
- Antes de escribir, **entrada, proceso y salida**; lo que fija el negocio es una constante con nombre.
- Asignar es evaluar la derecha y guardar en la izquierda: **reemplaza**, y no avisa.

???
Volver a la pregunta del principio y a las hipótesis del tablero: no era la máquina ni un truco. Una revisa uno por uno y no supone nada; la otra aprovecha el orden. Por eso conviene mirar el código antes de pedir más máquina.

## Para practicar: la evaluación del capítulo

- **Ordenar** los pasos de la liquidación de la cuota, con el seguro incluido.
- Las tres **trazas** del capítulo, a mano y antes de ver la respuesta.
- **Cuestionario integrador** de diez preguntas, dos por sección, con puntuación automática.
- El ejercicio de interpretación: qué se le puede afirmar al cliente del crédito.

???
Está en el material, en cada sección y en la última lección («Evaluación y glosario»). Insistir en responder antes de ver las soluciones: vale más un error propio que una respuesta correcta leída. Lo que viene: el capítulo 3 convierte el análisis de entrada, proceso y salida en el Formato Definición y Análisis, y la traza en el método formal para encontrar fallos que la máquina no reporta.
