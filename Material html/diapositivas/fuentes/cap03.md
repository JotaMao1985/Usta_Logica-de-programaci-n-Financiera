---
modulo: ../../03_LPF_Control_Secuencial.html
agenda: si
duracion: 90
---

<!--
  Capítulo 3 · Control secuencial.
  El capítulo tiene 6 horas en el syllabus; se suponen 90 minutos de exposición y el resto
  de práctica con el material (trazas guiadas, ordenar pasos, el cuestionario y el taller
  evaluable). Si se reparte en dos sesiones, el corte natural está entre las secciones 3 y 4.

  El arco:
  · La pregunta de la clase: la nómina de 1 400 empleados corrió en segundos, sin un solo
    mensaje de error, y el lunes llegan los reclamos. ¿Cómo se encuentra un fallo que la
    máquina no reporta?
  · Lo que hace falta para responderla: cuándo el orden de dos instrucciones es negociable (1),
    qué se pierde al asignar (2), en qué orden calcula la máquina una expresión (3), cómo se
    ejecuta un programa a mano y se deja constancia (4), y la rutina de la nómina, trazada (5).
  · La respuesta, en el cierre: con una tabla de traza. El fallo está en la fila donde una
    variable deja de significar lo que su nombre dice: la rutina reasignaba `salario` y
    calculaba la salud sobre lo que quedaba.

  Quedan fuera, para el material: ordenar los pasos de la factura y del CDT, la traza del
  intercambio con temporal (se hizo en el capítulo 2), el comparador de las dos mitades, la
  traza larga de la factura con retención, el comparador de las dos ofertas, la calculadora
  de tasas, los dos E8 y el glosario.
-->

## La nómina corrió sin errores y el lunes llegan los reclamos. ¿Cómo se encuentra el fallo? {.gancho etiqueta="La pregunta de hoy"}

Son 1 400 empleados y ni un mensaje de error. Nadie escribió mal una fórmula, y el sistema hizo exactamente lo que le pidieron. El caso es inventado.

???
Es la apertura del capítulo. Preguntar por dónde empezarían a buscar: «revisar las fórmulas», «correrlo otra vez», «mirar el registro de errores». Anotarlas; no hay registro que mirar, porque no hubo error. Transición: el fallo estaba en el orden de dos instrucciones, así que se empieza por el orden.

# La secuencia: el orden importa {seccion=cap1}

> Una factura de 8 000 000, un descuento de 200 000 y 19 % de IVA. Descontar antes o después del impuesto son las mismas dos líneas. ¿Dan el mismo total?

???
Pedir que voten sin calcular. La diferencia cabe en una factura; piense en un proveedor que emitiera mil al mes.

## En una secuencia cada instrucción se ejecuta una vez, y en el orden en que está escrita

::: definicion [Secuencia]
Estructura de control en la que las instrucciones se ejecutan una tras otra, cada una exactamente una vez y en el orden en que están escritas.
:::

- No hay preguntas, no hay saltos, no hay vueltas atrás.
- La selección y la repetición la contienen: dentro de un `Si` o de un `Mientras` hay, otra vez, una secuencia.
- Un error de orden **no produce ningún mensaje**: el programa corre y la cifra sale.

???
Los algoritmos del curso se arman con tres estructuras: secuencia, selección (capítulo 4) y repetición (capítulo 5). Esta va primera porque las otras dos la contienen. Que sea la más simple no la vuelve inofensiva. Transición: el caso de la factura, dibujado.

## Una secuencia pura: una entrada, una salida y ninguna flecha que vuelva {columnas=1:1}

```pseudo Liquidación de la factura {resaltar=6-8}
Inicio
    valorFactura <- 8000000
    descuento    <- 200000
    tasaIva      <- 0.19

    base  <- valorFactura - descuento
    iva   <- base * tasaIva
    total <- base + iva

    Escribir "Total: ", total
    //> Total: 9282000
Fin
```

|||

![En azul, el estado después de cada instrucción](recursos/cap03/cap1-1.svg)

???
Recorrer el diagrama de arriba abajo leyendo el estado que deja cada instrucción: base 7 800 000, IVA 1 482 000, total 9 282 000. Los símbolos son los del capítulo 2. En el diagrama los datos se leen; en el bloque van asignados. Se quitaron los comentarios y las dos primeras escrituras (base e IVA), que están en el material. Transición: ¿quién dijo que el descuento va primero?

## El orden de las tres operaciones lo fija la norma tributaria, no el lenguaje {fuente="Presidencia de la República de Colombia (1989), arts. 454 y 468"}

$$\text{base} = \text{valorFactura} - \text{descuento} \qquad \text{IVA} = \text{base} \times 0{,}19$$

- Los descuentos efectivos que constan en la factura, sin condición, no forman parte de la **base gravable**.
- La tarifa general del impuesto es del 19 %.

???
Es el Estatuto Tributario. El artículo pide además que el descuento sea normal según la costumbre comercial; el caso lo supone. Un descuento por pronto pago no cabe en esa regla tal como está escrita, porque depende de una condición: por eso el caso usa uno concedido sin condición. La factura y sus cifras son inventadas, y la liquidación deja por fuera retenciones y otras tarifas. Transición: ¿y si las líneas quedan en otro orden?

## El descuento se resta después de calcular el IVA. ¿Qué imprime la última línea? {.pregunta tipo=E2 columnas=1:1}

```pseudo El mismo cálculo, en otro orden
base  <- valorFactura
iva   <- base * tasaIva
base  <- base - descuento
total <- base + iva

Escribir "Total: ", total
```

|||

- **a.** 9 282 000, igual que antes.
- **b.** 9 320 000.
- **c.** 9 520 000: el descuento no llega a aplicarse.
- **d.** Un error: `base` se asigna dos veces.

::: respuesta
**b.** El IVA se calculó sobre los 8 000 000 completos: 1 520 000. Son **38 000 de más** por factura, y el programa no advierte nada.
:::

???
Los tres datos son los mismos de antes: 8 000 000, 200 000 y 0.19; no se repiten en el bloque para que quepa. La base sí termina en 7 800 000, y por eso el total es 7 800 000 + 1 520 000. El programa responde a otra pregunta, el IVA de una factura sin descuento sumado a la base que sí lo tiene, y la presenta como si fuera la respuesta. Transición: entonces, ¿cuándo se puede cambiar el orden?

## Dos instrucciones se pueden intercambiar si ninguna lee lo que la otra escribe

::: tarjetas
### Orden libre
`valorFactura <- 8000000`

`descuento <- 200000`

Ninguna lee ni modifica una variable que la otra modifica.
### Orden obligatorio
`base <- valorFactura - descuento`

`iva <- base * tasaIva`

La segunda **lee** lo que la primera **escribe**.
:::

> La regla dice cuándo el intercambio es seguro, no cuándo está prohibido.

???
Es la regla de dependencia. Completa, excluye también dos salidas a pantalla seguidas, que al cambiar de lugar cambian el orden de lo impreso. Y hay pares que se leen y se escriben entre sí y dan lo mismo: dos restas sobre la misma variable. Por eso, si una lee lo que la otra escribe, hay que comprobar. Transición: lo que hay que llevarse de la sección.

## El orden equivocado no lo detecta la máquina: es un error de modelo del negocio {.idea}

El programa corre y responde, impecablemente, una pregunta que nadie hizo.

???
Es el aviso de la sección 1. A esto el capítulo lo llama fallo silencioso: no interrumpe la ejecución ni produce mensaje, y entrega una cifra plausible. Transición: la instrucción que más fallos silenciosos produce es la más inocente del lenguaje.

# Leer, asignar, escribir {seccion=cap2}

> Una rutina de tesorería intercambia los saldos de dos cuentas en dos líneas que parecen imposibles de escribir mal. Al terminar, las dos cuentas tienen el mismo saldo.

???
Sin condiciones ni ciclos. El cierre no cuadra. La pregunta de la sección: ¿cuándo importa el valor que se pierde al asignar?

## Las secuencias de este capítulo se construyen con tres instrucciones

| Instrucción | Qué hace | Pseudocódigo |
|---|---|---|
| **Lectura** | Trae un dato de fuera y lo guarda en una variable | `Leer capital` |
| **Asignación** | Calcula un valor y lo guarda en una variable | `interes <- capital * tasa` |
| **Escritura** | Muestra un valor. **No modifica ninguna variable** | `Escribir interes` |

???
Son la entrada, el proceso y la salida del capítulo 2, vistas línea por línea. En los bloques del curso el dato se lee del teclado en Python y en R, y de una celda de la hoja en VBA: es una convención del material y una diferencia de acento, no de lógica. Transición: la del medio es la que borra.

## Tres asignaciones sobre `saldo`, en orden. ¿Qué imprime la última línea? {.pregunta tipo=E2 columnas=1:1}

```pseudo Una variable que se lee a sí misma
Inicio
    saldo <- 1200000
    saldo <- saldo + 350000
    saldo <- saldo - 500000
    Escribir saldo
Fin
```

|||

- **a.** 700 000
- **b.** 1 050 000
- **c.** 1 200 000
- **d.** Un error: `saldo` está a los dos lados.

::: respuesta
**b.** 1 200 000 → 1 550 000 → **1 050 000**: cada línea parte del saldo que dejó la anterior y lo reemplaza.
:::

???
La asignación se lee en dos tiempos, como en el capítulo 2: primero se calcula la derecha con lo que hay ahora, después se guarda a la izquierda borrando lo que hubiera. Quien marca 700 000 lee `saldo` como si guardara para siempre su primer valor. Es un acumulador, el patrón que el capítulo 5 repite dentro de un ciclo. Transición: si asignar borra, mire esta rutina.

## Las dos cuentas terminan con el mismo saldo. ¿Qué línea destruye un dato que hacía falta? {.pregunta tipo=E3}

```pseudo Traslado de saldos, sin variable temporal
Inicio
    // Traslado de saldos entre dos cuentas de tesoreria
    cuentaA <- 340000000
    cuentaB <- 85000000
    cuentaA <- cuentaB
    cuentaB <- cuentaA
    Escribir "Cuenta A: ", cuentaA, "  Cuenta B: ", cuentaB
Fin
```

::: respuesta
Línea 5, **sobrescritura antes de lectura**. Las dos quedan con 85 000 000 y los 340 000 000 de la A desaparecen sin aviso.
:::

???
La línea 6 no falla por sí sola: copia lo que encuentra, que ya es 85 000 000. Un descuadre así no queda en ningún registro de errores, porque no hubo error: aparecería al conciliar. En Python y en R el mismo fallo cae en la línea 4, y en VBA en la 6: los números de línea cambian con el lenguaje. Las cuentas y sus saldos son inventados. Transición: el arreglo es una línea más.

## El intercambio son tres asignaciones, no dos: la primera solo guarda

```pseudo Intercambio de saldos, con variable temporal {resaltar=5}
Inicio
    cuentaA <- 340000000
    cuentaB <- 85000000

    temporal <- cuentaA        // se guarda ANTES de sobrescribir
    cuentaA  <- cuentaB
    cuentaB  <- temporal

    Escribir "Cuenta A: ", cuentaA
    //> Cuenta A: 85000000
    Escribir "Cuenta B: ", cuentaB
    //> Cuenta B: 340000000
Fin
```

???
La línea resaltada no toca ninguna de las dos cuentas, y sin ella el algoritmo no funciona. Es la variable que el capítulo 2 llamó auxiliar; el patrón reaparece cada vez que una rutina mueve saldos, posiciones o cupos. La traza completa está en el material (sección 2). Se quitó el comentario inicial. Transición: a la derecha de la flecha no siempre hay una resta sencilla.

# Expresiones y precedencia {seccion=cap3}

> El contrato fija la comisión en el 3 % sobre el capital más los intereses. Alguien escribe `capital + interes * 0.03` y el sistema lo acepta. ¿Cobra lo que dice el contrato?

???
La cláusula y la línea se leen igual. La línea suma el capital completo más el 3 % de los intereses: el producto va antes que la suma. Es la quinta pregunta del cuestionario integrador; escribirlo bien cuesta un paréntesis.

## Una expresión se evalúa en el orden que fija la precedencia, no en el que está escrita

| Prioridad | Operadores | Se evalúa |
|---|---|---|
| 1.ª | `( )` | Primero, siempre. De dentro hacia fuera |
| 2.ª | Potencia: `^`; `**` en Python | De derecha a izquierda, salvo en VBA |
| 3.ª | `*` `/` `MOD` `DIV` | De izquierda a derecha |
| 4.ª | `+` `-` | De izquierda a derecha |
| 5.ª | Relacionales y lógicos | Al final (capítulo 4) |

???
Resume las tablas del capítulo 1, con los operadores del pseudocódigo. No se trata de memorizarla sino de usarla. En R y en VBA el residuo y la división entera tienen otra prioridad, como se vio en el capítulo 1. Transición: la segunda fila tiene una trampa doble.

## `2 ^ 3 ^ 2` no vale lo mismo en los cuatro lenguajes {columnas=1:1 fuente="Python Software Foundation (2026a), «Expresiones», §6.9"}

| Lenguaje | Se escribe | Resultado |
|---|---|---|
| Pseudocódigo | `2 ^ 3 ^ 2` | 512 |
| Python | `2 ** 3 ** 2` | 512 |
| R | `2 ^ 3 ^ 2` | 512 |
| VBA | `2 ^ 3 ^ 2` | **64** |

|||

::: danger [En Python, ^ no es la potencia]
Es el XOR bit a bit de dos enteros. Copiar `2 ^ 3 ^ 2` del pseudocódigo a Python no da error: da **3**.
:::

El remedio es el mismo en los dos casos: **escribir el paréntesis**.

???
Pseudocódigo, Python y R resuelven la potencia de derecha a izquierda: primero 3 ^ 2, después 2 ^ 9. VBA, de izquierda a derecha: 8 ^ 2. El silencio de Python es de los enteros: con una tasa decimal, como en `(1 + 0.02) ^ 12`, sí se detiene con un error de tipo. Todo está ejecutado en el material. Transición: el paréntesis que más se olvida es el de un promedio.

## La barra de fracción agrupa por sí sola; el código no tiene barra

$$\text{promedio} = \frac{\text{saldoInicial} + \text{saldoFinal}}{2}$$

```pseudo Comisión de manejo sobre el saldo promedio {resaltar=4}
saldoInicial <- 10000000
saldoFinal   <- 6000000
tasaComision <- 0.005
promedio <- (saldoInicial + saldoFinal) / 2
comision <- promedio * tasaComision
Escribir "Comision: ", comision
//> Comision: 40000
```

???
La cuenta cobra el 0,5 % sobre el saldo promedio del mes, que aquí se toma entre dos saldos para que quepa en una línea; la cuenta y la comisión son inventadas. Se quitaron `Inicio`, `Fin`, el comentario y la escritura del promedio (8 000 000). Transición: quite el paréntesis y pregunte.

## Sin el paréntesis, ¿qué imprime la línea 4? {.pregunta tipo=E2 columnas=1:1}

```pseudo La misma línea, sin paréntesis
1  saldoInicial <- 10000000
2  saldoFinal   <- 6000000
3  promedio     <- saldoInicial + saldoFinal / 2
4  Escribir promedio
```

|||

- **a.** 8 000 000: el paréntesis solo ayuda a leer.
- **b.** 11 000 000
- **c.** 13 000 000
- **d.** 16 000 000

::: respuesta
**c.** Primero se divide 6 000 000 entre 2 y después se suma. Es un número plausible, no un error.
:::

???
Los números de línea van dentro del bloque, como en el material. La expresión sigue siendo válida y el programa corre: lo que cambia es qué se divide entre dos, y eso lo decide la tabla, no la intención de quien escribió. Transición: ¿cuánto cuesta ese paréntesis?

## Es lo que se cobra de más en cada comisión por un paréntesis que falta {.dato cifra="62,5 %"}

Sobre 13 000 000, el 0,5 % son 65 000; sobre el promedio de verdad, 40 000.

???
65 000 entre 40 000 es 1,625. Nadie escribió mal la fórmula y el resultado está mal. Para el descanso o para casa: `(a + b) / 2` y `a / 2 + b / 2` dan lo mismo con división decimal y dejan de coincidir con la entera (comparador de la sección 3). Transición: tres secciones de fallos que no avisan. Hace falta un método para encontrarlos.

# La prueba de escritorio {seccion=cap4}

> El fallo de la nómina tardó un fin de semana en aparecer y unos minutos en encontrarse. Quien lo encontró no necesitó ningún programa: una hoja y una tabla.

???
Dibujó una columna por variable y ejecutó la rutina a mano, instrucción por instrucción. En una de las filas, el salario ya no era el salario base. La pregunta de la sección: qué columnas lleva esa tabla y cuándo se escribe una fila.

## Trazar es ejecutar el programa con la cabeza y dejar constancia

::: definicion [Prueba de escritorio, o traza]
Ejecución manual de un algoritmo, instrucción por instrucción, registrando en una tabla el valor de cada variable después de cada paso.
:::

- Sirve sobre todo cuando el programa **no falla**: ¿en qué instrucción la cifra dejó de significar lo que debía?
- No necesita computador, ni que el algoritmo esté escrito en un lenguaje.

???
No es una técnica de principiantes que después se abandone: es el método del capítulo. Hay herramientas que hacen algo parecido sobre la máquina, como el depurador de Python, que el material cita; en el curso la traza va primero porque sirve aunque todavía no haya programa. Junto con el análisis de entrada, proceso y salida del capítulo 2, es el Formato Definición y Análisis que pide el syllabus. Transición: la tabla tiene cuatro reglas.

## La tabla de traza tiene cuatro reglas

| Regla | En la práctica |
|---|---|
| **Una columna por variable** | Se fijan antes de empezar, leyendo el código. La salida se anota aparte |
| **Una fila por instrucción ejecutada** | Comentarios, líneas en blanco, `Inicio` y `Fin` no ocupan fila. `Escribir` sí |
| **Cada fila arrastra la anterior** | Solo cambia lo que esa instrucción escribió |
| **Antes de la primera fila no hay nada** | Se escribe `—`, no `0`: cero es un valor y «sin valor» no lo es |

???
Copiar el resto de la fila no es relleno: es la forma de darse cuenta de que una variable lleva veinte líneas conservando un valor que ya no corresponde. En VBA tampoco ocupan fila `Sub`, `End Sub` ni `Dim`. La raya es una convención del método, no una descripción de la máquina. Transición: una traza completa.

## Cada variable se asigna una sola vez, y la tabla se llena en diagonal

| Instrucción | capital | tasa | plazo | interes | total |
|---|---|---|---|---|---|
| `capital <- 20000000` | 20000000 | — | — | — | — |
| `tasa <- 0.018` | 20000000 | 0.018 | — | — | — |
| `plazo <- 6` | 20000000 | 0.018 | 6 | — | — |
| `interes <- capital * tasa * plazo` | 20000000 | 0.018 | 6 | **2160000** | — |
| `total <- capital + interes` | 20000000 | 0.018 | 6 | 2160000 | **22160000** |

> Se anota la expresión con los valores sustituidos: `20000000 * 0.018 * 6 = 2160000`.

???
Es la traza guiada 1 del material, donde se avanza instrucción por instrucción y se puede cambiar de lenguaje: los números de línea cambian y los valores no. Faltan las dos filas de `Escribir`, que repiten el estado y muestran la salida. Escribir la expresión con los valores obliga a mirar las unidades de cada factor: la tasa es mensual y el plazo también. El crédito es inventado, con interés simple. Transición: lo normal es lo contrario, una variable que recibe valor muchas veces.

## Una variable solo recuerda su último valor: la historia la guarda la tabla {columnas=3:2}

```pseudo Conciliación de la cuenta de recaudo
Inicio
    saldo <- 45000000
    saldo <- saldo + 12500000     // consignación del día
    saldo <- saldo - 8300000      // cheque al proveedor
    saldo <- saldo - 45000        // comisión bancaria

    Escribir "Saldo conciliado: ", saldo
    //> Saldo conciliado: 49155000
Fin
```

|||

| Fila | saldo |
|---|---|
| 1 | 45000000 |
| 2 | 57500000 |
| 3 | 49200000 |
| 4 | **49155000** |

???
Es la traza guiada 2. Cuatro asignaciones sobre una sola variable y un único valor sobreviviente: si está mal, el valor final no dice en cuál se torció. Si faltara la comisión, el saldo saldría redondo y plausible: 49 200 000. Es la segunda razón de ser de la tabla, y la que la vuelve indispensable en el capítulo 5, donde un ciclo asigna sobre la misma variable doscientas cuarenta veces. Se quitó el comentario inicial y se acortó uno. Transición: a veces el orden no lo impone el lenguaje, sino el contrato.

## El contrato dice «después»: hay que traducirlo a un orden

```pseudo Causación del mes y abono extraordinario {resaltar=6-7}
Inicio
    saldo <- 12000000
    tasa  <- 0.022            // mensual
    abono <- 3000000

    interes <- saldo * tasa   // se causa sobre el saldo del periodo
    saldo   <- saldo - abono  // el abono se aplica al vencimiento

    Escribir "Interes causado: ", interes
    //> Interes causado: 264000
    Escribir "Nuevo saldo: ", saldo
    //> Nuevo saldo: 9000000
Fin
```

???
La regla del caso: el interés del mes se causa sobre el saldo que estuvo vigente durante el mes, los 12 000 000, y el abono llega el día del vencimiento y se aplica después. Ese «después» es una cláusula, no una instrucción. Es la traza guiada 3. El caso y sus cifras son inventados. Se quitó el comentario inicial. Transición: las dos líneas resaltadas se pueden escribir al revés sin que el programa proteste.

## Con las dos líneas en el otro orden, ¿cuánto interés se causa? {.pregunta tipo=E3 columnas=1:1}

```pseudo El abono, antes de causar
saldo <- 12000000
tasa  <- 0.022
abono <- 3000000
saldo   <- saldo - abono
interes <- saldo * tasa
Escribir "Interes causado: ", interes
Escribir "Nuevo saldo: ", saldo
```

|||

- **a.** 264 000: lo que cambia es el nuevo saldo.
- **b.** 330 000: cobra 66 000 de más.
- **c.** 198 000: deja de causar 66 000.
- **d.** 66 000: solo sobre el abono.

::: respuesta
**c.** El interés se calcula sobre 9 000 000. Otra **sobrescritura antes de lectura**: la línea 4 cambia un dato antes de que el cálculo del mes lo haya usado.
:::

???
En el material el bloque lleva `Inicio`, `Fin` y un comentario, y la línea del error es la 6; aquí, sin esas tres líneas, es la 4. La línea siguiente no tiene nada malo: calcula sobre el saldo que encuentra, que ya es el del mes siguiente. Es el mismo error del traslado de saldos, con una diferencia: aquí el valor perdido se podría reconstruir, porque el abono sigue guardado, pero el programa no lo hace. Transición: 66 000 no parece mucho.

## Es lo que dejaría de causarse al mes en una cartera con 1 200 abonos así {.dato cifra="$79 200 000"}

1 200 × 66 000. No aparecerían en el ingreso por intereses ni en ningún registro de errores, porque no hubo ningún error.

???
La cartera de 1 200 abonos es un supuesto del material, para dar escala. Transición: la traza también dice cómo conviene escribir una cuenta larga.

## La versión de una línea ocupa una fila en la traza; la de cuatro se puede auditar {columnas=1:1 fuente="tarifas: Presidencia de la República de Colombia (1989), art. 468; Ministerio de Hacienda y Crédito Público (2016), art. 1.2.4.9.1"}

```pseudo Versión A · todo en una línea
subtotal <- 24000000

total <- (subtotal - 1200000) * 1.19
         - (subtotal - 1200000) * 0.025
```

|||

```pseudo Versión B · con variables intermedias
subtotal <- 24000000

base      <- subtotal - 1200000
iva       <- base * 0.19
retencion <- base * 0.025
total     <- base + iva - retencion
```

???
Una factura con descuento por volumen, IVA y retención en la fuente del 2,5 % sobre el valor antes de IVA; el material explica los supuestos (sección 4, «Las expresiones intermedias»). Las dos dan 26 562 000. La A solo puede estar bien o mal: no hay dónde mirar. En la B cada fila se contrasta con lo que dice la factura: base 22 800 000, IVA 4 332 000, retención 570 000. El criterio del capítulo: una expresión con más de dos operadores y algún término repetido pide variables intermedias. La línea de la versión A va partida en dos para que quepa; en el material es una sola. Transición: ahora trazan ustedes.

## Una obligación de 8 500 000 lleva 45 días vencida. ¿Qué vale cada variable al final? {.pregunta tipo=E1}

```pseudo Causación de intereses de mora
1  saldoVencido <- 8500000
2  diasMora     <- 45
3  interesMora  <- saldoVencido * 0.025 * (diasMora / 30)
4  totalACobrar <- saldoVencido + interesMora
5  Escribir totalACobrar
```

::: respuesta
`interesMora` = **318750** y `totalACobrar` = **8818750**. 45 días son un mes y medio: la tasa es mensual, así que el plazo se expresa en meses antes de multiplicar.
:::

???
Cinco minutos en papel, con la tabla completa: cuatro columnas, cinco filas, raya donde todavía no hay valor. La última fila no cambia nada: escribir no modifica variables. La mora al 2,5 % mensual y los meses de 30 días son supuestos del ejercicio. Transición: con el método en la mano, cuatro rutinas del oficio.

# Casos financieros {seccion=cap5}

> Dos ofertas para el mismo cliente: un crédito al 1,8 % mensual y otro al 24 % nominal anual con capitalización mensual. ¿Cuál le cuesta menos?

???
Una cifra es mensual y la otra anual: compararlas de frente es comparar metros con pies. El cálculo que falta cabe en tres líneas. Las ofertas son inventadas.

## Cuatro rutinas del área financiera, y las cuatro son secuencias puras

| Rutina | Entrada | Proceso | Salida |
|---|---|---|---|
| **Interés simple** | capital, tasa, plazo | Un producto y una suma | interés y total |
| **Descuento comercial** | valor nominal, tasa, plazo | Descuento sobre el *valor nominal* | valor a recibir hoy |
| **Conversión de tasas** | tasa nominal, capitalizaciones | Una división y una potencia | tasa efectiva |
| **Liquidación de nómina** | salario y porcentajes de ley | Deducciones sobre la *misma* base | neto a pagar |

???
No hay una sola decisión ni un solo ciclo. Lo que cambia es qué entra, qué se calcula y qué sale: el análisis del capítulo 2, aplicado cuatro veces. La primera ya está trazada: es el crédito de la sección anterior. Las otras tres traen cada una su trampa. Transición: la del descuento.

## El descuento comercial se calcula sobre el valor nominal, no sobre lo que se entrega

$$D = VN \times d \times n \qquad VR = VN - D$$

- Una factura de **15 000 000** que vence en 60 días, descontada al **1,5 % mensual**.
- Descuento: 15 000 000 × 0,015 × 2 = **450 000**.
- El proveedor recibe hoy **14 550 000**.

???
Un banco le compra la factura al proveedor, le entrega hoy el valor menos el descuento y la cobra completa al vencimiento. La estructura es idéntica a la del interés simple: tres datos, dos cálculos, dos escrituras; el bloque está en el material (sección 5). Las cifras son inventadas. Transición: ¿el costo fue el 1,5 %?

## Es lo que le costó al proveedor en dos meses, medido sobre lo que recibió {.dato cifra="3,09 %"}

450 000 ÷ 14 550 000. Al mes son 1,55 % repartido por igual, o 1,53 % compuesto: más que el 1,50 % pactado.

???
La tasa se aplica sobre el valor nominal; el costo se mide sobre el valor recibido. Es la misma operación leída desde los dos extremos, y la diferencia crece con el plazo. ¿Le convino? El número solo no lo resuelve: depende de lo que gana o evita con ese dinero. Interpretar es poner el resultado al lado de la alternativa (E7 de la sección 5). Transición: la segunda trampa es de unidades.

## De nominal a efectiva en dos pasos, y en este orden: repartir y componer

$$i_p = \frac{J}{m} \qquad i_e = \left(1 + i_p\right)^{m} - 1$$

```pseudo De nominal anual a efectiva anual {resaltar=4}
nominal   <- 0.24         // 24 % anual
m         <- 12           // capitalizaciones por anio
periodica <- nominal / m
efectiva  <- (1 + periodica) ^ m - 1
Escribir "Tasa efectiva anual: ", efectiva
//> Tasa efectiva anual: 0.268242
```

???
J es la tasa nominal anual, m el número de capitalizaciones del año. La línea resaltada arrastra la precedencia de la sección 3: la potencia se evalúa antes que la resta del final. La periódica da 0.02. Se quitaron `Inicio`, `Fin`, el comentario y la escritura de la periódica. En el material hay una calculadora que reescribe la fórmula con los valores sustituidos. Transición: el mismo 24 % puede ser tres cosas.

## «24 % anual» no es una tasa completa: falta decir cada cuánto capitaliza

::: tarjetas {.paso}
### Una vez al año
**24 %** efectivo anual
### Cada mes
**26,82 %** efectivo anual
### A diario
**27,11 %** efectivo anual
:::

> Cuando una oferta dice solo «24 % anual», la primera pregunta es de lectura del contrato.

???
Con una sola capitalización al año no hay interés sobre interés, y la nominal y la efectiva coinciden. La diaria va sobre base 360, como en la calculadora del material. Es la última pregunta del cuestionario integrador. Transición: de vuelta a las dos ofertas.

## El cliente pide 20 000 000 a un año, en un solo pago. ¿Qué se le dice? {.pregunta tipo=E7}

Las tasas efectivas ya están calculadas: **23,87 %** la oferta A y **26,82 %** la B.

- **a.** Que le conviene la B: el 1,8 % se cobra doce veces.
- **b.** Que cuestan casi lo mismo: 1,8 × 12 = 21,6 %.
- **c.** Que no se puede saber sin conocer el número de cuotas.
- **d.** Que le conviene la A, y que la diferencia es de unos 590 000 pesos.

::: respuesta
**d.** 2,95 puntos sobre 20 000 000 que se deben el año entero. La cifra en pesos convierte el cálculo en una recomendación.
:::

???
La A es la del 1,8 % mensual: (1 + 0.018) ^ 12 − 1 = 0.238721. Con cuotas mensuales la diferencia sería menor, porque la deuda va bajando. Decir «la A es mejor» es correcto pero no es asesorar. El material añade la razón de oficio (E8 de la sección 5): dos leyes, la 1480 de 2011 y la 1748 de 2014, piden informar en términos efectivos anuales. Transición: queda la nómina de la apertura.

## Esta es la rutina de la nómina. ¿En qué fila `salario` deja de ser el salario base? {.pregunta tipo=E1 columnas=2:3}

```pseudo La nómina que produjo el reclamo
1  salario <- 4200000
2  pension <- salario * 0.04
3  salario <- salario - pension
4  salud   <- salario * 0.04
5  neto    <- salario - salud
6  Escribir neto
```

|||

| Paso | salario | pension | salud | neto |
|---|---|---|---|---|
| 1 | 4200000 | — | — | — |
| 2 | 4200000 | 168000 | — | — |
| 3 | ? | ? | ? | ? |
| 4 | ? | ? | ? | ? |
| 5 | ? | ? | ? | ? |

::: respuesta
En el **paso 3**: `salario` pasa a 4032000. La salud sale en 161280, no en 168000, y el neto en 3870720.
:::

???
Cinco minutos en papel: es la respuesta a la pregunta de hoy, y la encuentran ellos. La rutina reasignaba `salario` después de calcular la pensión y calculaba la salud sobre lo que quedaba. El empleado recibe unos pesos de más (3 870 720 frente a 3 864 000); lo grave no es el neto, sino que el aporte de salud queda calculado sobre una base que ya no es el salario. El salario es inventado. Transición: la versión correcta.

## Las dos deducciones se calculan sobre la misma base: no van en cascada {fuente="Congreso de la República de Colombia (1993), arts. 20 y 204; Presidencia de la República de Colombia (2007), arts. 1.º y 2.º"}

```pseudo Liquidación de nómina, la versión correcta {resaltar=3-4}
Inicio
    salario <- 4200000
    salud   <- salario * 0.04     // 4 % sobre el salario
    pension <- salario * 0.04     // 4 % sobre el MISMO salario
    neto    <- salario - salud - pension

    Escribir "Neto a pagar: ", neto
    //> Neto a pagar: 3864000
Fin
```

???
El aporte de salud del empleado es el 4 % del salario base de cotización; el de pensión también resulta del 4 %, la cuarta parte de la cotización total del 16 %; y las dos se calculan sobre la misma base. Es la Ley 100 de 1993 y el Decreto 4982 de 2007, que el material cita en la sección 5. Las dos líneas resaltadas leen `salario` y ninguna lo modifica: por eso se pueden intercambiar, según la regla de dependencia. La nómina deja por fuera otros descuentos que la ley prevé. Se quitaron el comentario inicial y las escrituras de salud y pensión (168 000 cada una).

## Después del paso 3, `salario` ya no significa lo que su nombre dice {.idea}

Las líneas siguientes no tienen forma de saberlo. Una variable que cambia de significado a mitad del programa es un fallo que solo se ve en la tabla.

???
Es la pista de la traza de la nómina. El arreglo no es renombrar: es no reasignar una variable cuyo valor todavía hace falta.

# Cierre y práctica {seccion=eval}

## Lo que se llevan hoy {.cierre}

- Un fallo que la máquina no reporta se encuentra **con una tabla de traza**: una columna por variable, una fila por instrucción.
- El de la nómina estaba en la fila donde `salario` dejó de ser el salario base.
- Dos instrucciones se intercambian solo si ninguna lee lo que la otra escribe.
- Asignar **borra**: lo que todavía hace falta se guarda antes.
- Ante una expresión con varios operadores, paréntesis; ante una cuenta larga, variables intermedias.

???
Volver a la pregunta del principio y a lo que propusieron: no había fórmula mal escrita ni registro que mirar. Una instrucción cambió un dato antes de que otra lo usara. La prueba de escritorio no se hace para saber el resultado, para eso está el computador, sino para saber por dónde pasó.

## Para practicar: el taller y la evaluación del capítulo

- Las tres **trazas guiadas** de la sección 4, cambiando de lenguaje a mitad de camino.
- La traza larga: la **factura con IVA y retención**, doce instrucciones.
- **Cuestionario integrador** de diez preguntas, dos por sección, con puntuación automática.
- En Moodle: el taller «Estructuras de Control Secuencial» y el «Formato Definición y Análisis».

???
Los ejercicios del material no piden escribir un programa desde cero; eso es el taller evaluable que el syllabus pide subir a Moodle. Lo que viene: el capítulo 4 rompe la línea recta con el `Si`, la primera instrucción que puede no ejecutarse, y la tabla de traza gana una columna para anotar por dónde pasó el flujo.
