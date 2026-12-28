---
modulo: ../../04_LPF_Control_Selectivo.html
agenda: si
duracion: 90
---

<!--
  Capítulo 4 · Control selectivo.
  El capítulo tiene 8 horas en el syllabus; se suponen 90 minutos de exposición y el resto
  de práctica con el material (el evaluador lógico, las trazas, el árbol de riesgo, el
  cuestionario y el taller evaluable). Si se reparte en dos sesiones, el corte natural está
  entre las secciones 3 y 4.

  El arco:
  · La pregunta de la clase: el motor de decisión aprobó un desembolso de 40 millones a un
    solicitante con score 480, setenta puntos por debajo del mínimo. Las cinco reglas están
    bien redactadas y ninguna sobra. ¿Qué estaba mal?
  · Lo que hace falta para responderla: en qué orden lee la máquina una condición y qué
    operandos no llega a mirar (1), la instrucción que puede no ejecutarse (2), los dos
    caminos de los que se recorre uno (3), la cascada, donde decide la primera condición que
    se cumple (4), cuándo la cascada debe ser un Segun (5), y cómo se le explica una decisión
    a quien la recibe (6).
  · La respuesta, en el cierre: el orden. La regla del ingreso alto iba primera, decidió
    ella, y las dos causales de rechazo quedaron debajo sin evaluarse.

  Quedan fuera, para el material: el evaluador lógico, la tabla de los cuatro solicitantes de
  De Morgan, la guardia escrita con dos Si en VBA, ordenar los pasos de la mora y de la
  cuota, la traza de la selectiva doble, la traza guiada de la cascada, el comparador de la
  versión anidada, el comparador interactivo de las dos escalas, el árbol de riesgo, los
  tres E8, el emparejamiento y el glosario.
-->

## El motor aprobó 40 millones con score 480. Las cinco reglas estaban bien. ¿Qué falló? {.gancho etiqueta="La pregunta de hoy"}

El mínimo de originación era 550. Nadie tocó el sistema y ninguna regla sobra. El caso es inventado.

???
Es la apertura del capítulo: comité de cartera, martes. Preguntar qué revisarían primero: «una condición mal escrita», «un dato mal cargado», «un umbral equivocado». Anotarlas; las cinco reglas se van a leer en la sección 4 y las cinco están bien. Transición: antes de que haya un `Si`, hay que saber leer una condición como la lee la máquina.

# Condiciones {seccion=cap1}

> La regla decía: aprobar a quien supere tres millones de ingreso o llegue a 680 de score, siempre que el endeudamiento esté por debajo del 40 %. Se escribió tal cual, sin paréntesis.

???
Doscientos créditos después, alguien comparó la regla del documento con la del código. La pregunta de la sección: en qué orden lee la máquina una condición con Y, O y NO. No es de izquierda a derecha.

## La misma regla, con y sin paréntesis. ¿Qué valen `aprobadoA` y `aprobadoB`? {.pregunta tipo=E2}

```pseudo Estudio de crédito {resaltar=5-6}
ingreso       <- 6500000
score         <- 480
endeudamiento <- 68

aprobadoA <- ingreso > 3000000 O score >= 680 Y endeudamiento < 40
aprobadoB <- (ingreso > 3000000 O score >= 680) Y endeudamiento < 40
```

- **a.** Las dos, Verdadero. **b.** Las dos, Falso.
- **c.** `aprobadoA` Verdadero y `aprobadoB` Falso. **d.** Al revés.

::: respuesta
**c.** Sin paréntesis se lee `ingreso > 3000000 O (score >= 680 Y endeudamiento < 40)`: el ingreso basta y el crédito se aprueba.
:::

???
Una condición es un valor: vale verdadero o falso y se guarda en una variable, igual que un saldo, antes de que exista ningún `Si`. Pedir que voten antes de explicar la precedencia. El bloque no imprime nada; en el material el evaluador lógico permite probar las ocho combinaciones. Se quitaron los comentarios. La regla y sus umbrales son inventados. Transición: la fila de la tabla que el capítulo 3 dejó pendiente.

## `Y` se resuelve antes que `O`: es la fila que el capítulo 3 dejó pendiente

| Orden | Operadores | Observación |
|---|---|---|
| 1.ª | `( )` | Primero, siempre. De dentro hacia fuera |
| 2.ª a 4.ª | Los aritméticos | Los del capítulo 3 |
| 5.ª | `=` `<>` `<` `<=` `>` `>=` | Después de toda la aritmética |
| 6.ª | `NO` | El más fuerte de los tres lógicos |
| 7.ª | `Y` | Más fuerte que `O` |
| 8.ª | `O` | El último: el que se lleva las sorpresas |

> `A O B Y C` no es `(A O B) Y C`: es `A O (B Y C)`. Difieren en 2 de las 8 combinaciones.

???
Para los relacionales y los lógicos el orden es el mismo en los cuatro lenguajes; en Python y R la igualdad y la diferencia se escriben `==` y `!=`. Las dos combinaciones en que difieren tienen algo en común: ingreso alto y endeudamiento por encima del tope. Es el perfil que la regla quería detener. Si la regla dice «en todo caso», los paréntesis no son estilo: son la regla. Transición: el otro error de lectura aparece al negar.

## Al negar una condición compuesta, el conector también cambia

| Si niega esto… | …obtiene esto | El error |
|---|---|---|
| `NO (A Y B)` | `NO A O NO B` | `NO A Y NO B`: deja el conector |
| `NO (A O B)` | `NO A Y NO B` | `NO A O NO B` |

- Se aprueba con `score >= 680 Y endeudamiento < 40`.
- Se rechaza con `score < 680 O endeudamiento >= 40`.

> Quien deja el `Y` solo rechaza a quien falla en las dos cosas a la vez.

???
Son las leyes de De Morgan. Una regla de rechazo suele nacer como la negación de una de aprobación, y ahí aparece el error. El material trae cuatro solicitantes: de los tres que debían rechazarse, la regla con el conector sin cambiar deja pasar a dos, justamente los que fallan en una sola cosa (sección 1). Transición: a negar.

## `califica <- antiguedad >= 24 Y diasMora = 0`. ¿Cuáles identifican a quien NO califica? {.pregunta tipo=E2}

- **a.** `noCalifica <- antiguedad < 24 Y diasMora <> 0`
- **b.** `noCalifica <- NO califica`
- **c.** `noCalifica <- antiguedad <= 24 O diasMora <> 0`
- **d.** `noCalifica <- antiguedad < 24 O diasMora <> 0`

::: respuesta
**b** y **d**, que son la misma cosa. La **b** niega la condición entera, y sigue siendo exacta si mañana cambia la política.
:::

???
Tiene dos respuestas correctas; avisarlo. Un cliente califica para un aumento de cupo si lleva al menos 24 meses en el banco y no tiene días de mora. Con la **a**, un cliente con 30 meses y una mora vigente seguiría calificando. Con la **c**, queda por fuera quien lleva exactamente 24 meses sin mora, que sí califica. El cupo y sus requisitos son inventados. Transición: qué operandos llega a mirar la máquina.

## La guardia protege la división en tres lenguajes; en VBA no protege nada {fuente="operadores lógicos de VBA: Microsoft (2026), §5.6.9.1"}

```pseudo Una tarjeta que este mes no se usó {resaltar=4}
compras <- 0
total   <- 0

consumoAlto <- compras <> 0 Y total / compras > 500000
```

Con `compras` en 0, el segundo operando **no se evalúa**.

::: danger [El único de los cuatro que no perdona]
`And` y `Or` de VBA evalúan **siempre los dos lados**: la división se ejecuta y el procedimiento se detiene. Allí la guardia son dos `Si` anidados.
:::

???
Es el cortocircuito usado a propósito: la condición guardia pone delante la comprobación que protege a la que viene detrás. Así evalúan el pseudocódigo, Python y R, este con `&&` y `||`. En VBA, con 0 entre 0, el error es el 6, «Desbordamiento»; con un total distinto de cero sería el 11. La especificación trae seis operadores lógicos y `AndAlso` no está entre ellos. La versión con dos `If` está en la sección 2 del material. Se quitaron los comentarios. Transición: con la condición bien leída, la primera decisión.

# Selectiva simple {seccion=cap2}

> El recargo por mora se aplicaba a partir del día 31 y el corte de facturación caía el día 30. En catorce meses no se cobró ni una vez, y ningún reporte lo dijo.

???
La condición era correcta y el programa corría sin un solo error. No hay reporte de lo que no se ejecutó: en el registro, esas facturas se ven igual que las que estaban al día.

## Desde aquí una instrucción puede ejecutarse una vez o ninguna, y depende de los datos

::: definicion [Selectiva simple]
Estructura con una condición y un bloque que se ejecuta solo si es verdadera. Si es falsa no ocurre nada, y ese «nada» no deja rastro.
:::

- Si la condición es falsa, el programa salta el bloque y sigue en la línea de después.
- No hay alternativa, no hay aviso.
- Dentro del bloque hay, otra vez, una secuencia.

???
En el capítulo 3 cada instrucción escrita se ejecutaba exactamente una vez. Desde este punto, cuál de las dos cosas pasó no se deduce leyendo el código. Transición: el recargo de la apertura.

## La factura lleva 30 días de mora. ¿Qué total imprime la rutina? {.pregunta tipo=E2 columnas=1:1}

```pseudo Liquidación con recargo por mora
saldo    <- 4800000
diasMora <- 30
recargo  <- 0

Si diasMora > 30 Entonces
    recargo <- saldo * 0.05
FinSi

total <- saldo + recargo
Escribir "Total a pagar: ", total
```

|||

- **a.** 4 800 000
- **b.** 5 040 000
- **c.** 240 000
- **d.** Un error: `recargo` no llega a calcularse.

::: respuesta
**a.** `30 > 30` es falso: la frontera la decide el operador, no el número. Con 31 días, la misma rutina cobra 240 000.
:::

???
La línea `recargo <- 0` no es decoración: es lo que hace que el programa funcione cuando la rama no entra. Sin ella, la suma leería una variable sin valor, y en Python y en R el programa se detendría ahí. La factura y el 5 % son inventados; el material explica qué dice la ley sobre el interés de mora (sección 2). Se quitaron `Inicio`, `Fin` y la escritura del recargo. Transición: ¿cómo se deja constancia de que una línea no se ejecutó?

## La traza gana una columna: por dónde pasó el flujo

| Fila | Instrucción | flujo | recargo | total |
|---|---|---|---|---|
| 1 | `saldo <- 4800000` | ejecuta | — | — |
| 2 | `diasMora <- 30` | ejecuta | — | — |
| 3 | `recargo <- 0` | ejecuta | 0 | — |
| 4 | `Si diasMora > 30 Entonces` | **falso** | 0 | — |
| 5 | `recargo <- saldo * 0.05` | **salta** | 0 | — |
| 6 | `total <- saldo + recargo` | ejecuta | 0 | 4800000 |

???
Una fila por cada instrucción del programa, se ejecute o no; `Inicio`, `Fin` y `FinSi` no ocupan fila. En la del `Si` se anota verdadero o falso; en las demás, ejecuta o salta. La fila 5 depende de lo que dé la 4, y la 4 se evalúa con el dato exacto, no con lo que la regla parece querer decir. Falta la fila 7, `Escribir total`, que no cambia nada. Transición: lo que hay que llevarse.

## Que una línea no se ejecute es información: ese «salta» es el hallazgo {.idea}

Y toda variable que solo se asigna dentro de una rama, y se lee después, necesita un valor por defecto fuera de ella.

???
Cuando alguien reclama un cobro que no se hizo, esa fila es lo que hay que poder señalar. En VBA `Dim` ya deja la variable en 0; aun así se escribe el valor por defecto, porque declara la intención y no depende de una regla del lenguaje. Transición: ¿y si hay dos tarifas en vez de un recargo?

# Selectiva doble {seccion=cap3}

> Dos tarifas: una para el cliente preferencial y la plena para todos los demás. Quien tradujo la regla le puso a la plena su propia condición. ¿En qué caso se nota, y cuánto cuesta?

???
Quedaron dos condiciones independientes, una debajo de la otra, en vez de una alternativa. Dos `Si` seguidos no son un `Si…Sino`.

## `Si…Sino`: dos caminos, y se recorre exactamente uno {columnas=1:1}

```pseudo La tarifa de una transacción {resaltar=4-8}
Inicio
    esPreferencial <- Verdadero
    monto          <- 2000000
    Si esPreferencial Entonces
        tarifa <- monto * 0.002
    Sino
        tarifa <- monto * 0.005
    FinSi
    Escribir "Tarifa: ", tarifa
    //> Tarifa: 4000
Fin
```

|||

![Las dos flechas del rombo vuelven a juntarse](recursos/cap04/cap3-1.svg)

???
El rombo es el símbolo de la decisión, con dos salidas rotuladas. Las dos vuelven a juntarse antes de seguir: por eso se recorre exactamente una, nunca las dos ni ninguna. Cualquiera de los dos caminos asigna `tarifa`, así que aquí el valor por defecto no hace falta. El flujograma lee los dos datos; el bloque los trae asignados. Las tarifas del 0,2 % y del 0,5 % son inventadas. Transición: la versión que quedó en producción.

## El mismo cliente preferencial, con dos `Si` independientes. ¿Qué tarifa imprime? {.pregunta tipo=E2 columnas=1:1}

```pseudo La misma tarifa, con dos Si
esPreferencial <- Verdadero
monto          <- 2000000
tarifa         <- 0

Si esPreferencial Entonces
    tarifa <- monto * 0.002
FinSi

Si monto > 1000000 Entonces
    tarifa <- monto * 0.005
FinSi

Escribir "Tarifa: ", tarifa
```

|||

- **a.** 4 000
- **b.** 10 000
- **c.** 14 000: se suman las dos.
- **d.** 0

::: respuesta
**b.** Cumple las dos condiciones: los dos bloques se ejecutan y el segundo **pisa** lo que escribió el primero.
:::

???
No hay error ni advertencia: la segunda asignación es perfectamente válida. La segunda condición no es la negación de la primera, sino otra, y nada impide que un mismo cliente cumpla las dos. Transición: seis mil pesos de más por transacción.

## Es lo que se le cobraría de más al mes a un corporativo con 400 transacciones así {.dato cifra="$2 400 000"}

400 × 6 000. Paga 10 000 en vez de 4 000, y el programa nunca dejó de funcionar.

???
El corporativo de cuatrocientas transacciones es un supuesto del material, para dar escala. Transición: y hay un defecto simétrico.

## `Si…Sino` garantiza dos cosas que dos `Si` sueltos dejan en manos de quien escribe

::: tarjetas {.paso}
### Que no se ejecuten los dos bloques
Preferencial con 2 000 000: cumple las dos condiciones y paga **10 000** en vez de 4 000.
### Que se ejecute al menos uno
No preferencial con 800 000: no cumple ninguna y paga **0** en vez de 4 000.
:::

> Dos `Si` son lo correcto cuando los dos bloques deben poder ejecutarse juntos.

???
Los dos son datos normales, no casos extremos. El segundo es la pregunta E2 de la sección: 800 000 no supera el millón, la tarifa se queda en el 0 inicial y la transacción sale gratis; el valor por defecto evita la falla y hace que el cobro de cero pase inadvertido. El criterio (E8 de la sección 3): si las alternativas son excluyentes por naturaleza, la estructura debe decirlo. Ejemplo de dos `Si` bien usados: un descuento por antigüedad y además uno por volumen. Transición: ¿y cuando las alternativas son cinco?

# Anidadas y en cascada {seccion=cap4}

> Es el crédito de la apertura. La condición del score estaba escrita, probada y bien redactada, dos líneas más abajo de la que decidió.

???
El motor preguntaba primero por el ingreso, que el solicitante cumplía de sobra. La pregunta de la sección: qué pasa con las condiciones que quedan debajo de la que se cumple.

## Anidar es meter un `Si` dentro de una rama; encadenar, poner una alternativa tras otra {columnas=1:1}

```pseudo El ingreso solo se mira si el score pasó
Si score >= 550 Entonces
    Si ingreso < 1500000 Entonces
        decision <- "APROBADO CON CODEUDOR"
    Sino
        decision <- "APROBADO ESTANDAR"
    FinSi
Sino
    decision <- "RECHAZADO"
FinSi
```

|||

::: definicion [Cascada]
Serie de condiciones alternativas evaluadas en orden: la primera que resulta verdadera ejecuta su bloque, y ninguna de las siguientes se evalúa.
:::

`Sino Si` es un `Si` metido en el `Sino`, escrito sin abrir otro nivel.

???
En el bloque anidado, con un score de 500 el flujo va al `Sino` exterior y la pregunta por el ingreso no se plantea. Así se escribe la guardia de VBA. Una cascada entera se cierra con un solo `FinSi`, como `elif` en Python y `ElseIf` en VBA; en R, `else if` es literalmente un `if` a continuación del `else`. Se quitaron `Inicio`, `Fin`, los datos (score 620, ingreso 1 200 000) y la escritura. Transición: la política del comité, completa.

## La política de originación: cinco reglas, y los dos filtros de rechazo van primero {columnas=3:2}

```pseudo El orden del comité {resaltar=1-4}
Si score < 550 Entonces
    decision <- "RECHAZADO"
Sino Si endeudamiento > 60 Entonces
    decision <- "RECHAZADO"
Sino Si ingreso >= 5000000 Entonces
    decision <- "APROBADO PREFERENCIAL"
Sino Si ingreso < 1500000 Entonces
    decision <- "APROBADO CON CODEUDOR"
Sino
    decision <- "APROBADO ESTANDAR"
FinSi
```

|||

![Cada «Sí» sale por un lado; cada «No» baja al rombo siguiente](recursos/cap04/cap4-1.svg)

???
Dos causales de rechazo, dos de aprobación con condiciones y un caso por defecto: son cuatro condiciones, y la quinta regla no pregunta nada. Con el solicitante de la apertura (ingreso 6 500 000, score 480, endeudamiento 68 %) decide la primera línea: RECHAZADO. Una cascada es una sola columna de rombos; en cuanto un «Sí» sale, los de abajo no se recorren. La política y sus umbrales son inventados. Se quitaron `Inicio`, `Fin`, los datos y la escritura. Transición: ahora mueva una sola regla.

## Las mismas cinco reglas, con la del ingreso primero. ¿Qué decide el motor? {.pregunta tipo=E2 columnas=3:2}

```pseudo El orden que quedó en producción {resaltar=1-2}
Si ingreso >= 5000000 Entonces
    decision <- "APROBADO PREFERENCIAL"
Sino Si score < 550 Entonces
    decision <- "RECHAZADO"
Sino Si endeudamiento > 60 Entonces
    decision <- "RECHAZADO"
Sino Si ingreso < 1500000 Entonces
    decision <- "APROBADO CON CODEUDOR"
Sino
    decision <- "APROBADO ESTANDAR"
FinSi
```

|||

Ingreso 6 500 000 · score 480 · endeudamiento 68 %.

- **a.** RECHAZADO, por el score.
- **b.** RECHAZADO, por el endeudamiento.
- **c.** APROBADO PREFERENCIAL.
- **d.** APROBADO ESTANDAR.

::: respuesta
**c.** No se cambió ni una condición, ni una cifra, ni una decisión: solo el orden de las ramas.
:::

???
Es la respuesta a la pregunta de hoy, y la encuentran ellos. Aprobado, y a tasa preferencial, con un score setenta puntos por debajo del mínimo. Las tres condiciones que quedaban no se evaluaron: la cascada ya había decidido. En el material la traza guiada lo recorre instrucción por instrucción (sección 4). Transición: ¿por qué nadie lo vio antes?

## El defecto no está en ninguna línea: está en la relación entre dos de ellas

- Quien revisa lee cinco reglas y las encuentra correctas, **porque lo son**.
- Solo se manifiesta con quien cumple la regla de arriba **y** debía caer en una de abajo.
- Con los demás solicitantes, los dos órdenes dan exactamente lo mismo.
- El arreglo no toca ninguna condición: baja una regla por debajo de los dos filtros.

???
Es el E3 de la sección: la línea del ingreso no está mal escrita, está mal situada. Ejemplo del cuestionario: ingreso 7 200 000 con score 690 sale preferencial en los dos órdenes; ingreso 3 400 000 con score 510 sale rechazado en los dos; solo a quien tiene 7 200 000 y 510 le cambia la decisión. Un defecto de orden no cambia todas las decisiones, solo las del cruce. Transición: la regla de la sección.

## En una cascada decide la primera condición que se cumple; a las de abajo nadie las mira {.idea}

No es que den falso: es que no se evalúan. Por eso el orden de las ramas es parte de la lógica, no del estilo.

???
Es la regla que gobierna toda la sección. Mover un rombo de sitio cambia quién sale por dónde, sin tocar ninguna condición. Transición: ¿cuántos créditos son?

## Son los desembolsos al mes a clientes que la política rechaza, y a tasa preferencial {.dato cifra="≈ 10"}

Mil solicitudes al mes, un 8 % con ingresos altos y un 12 % de esos con score insuficiente: 1 000 × 0,08 × 0,12.

???
La cuenta da 9,6. Las mil solicitudes y los porcentajes son supuestos del material, para dar escala. El motor no registra ningún error: registra diez aprobaciones perfectamente normales. Transición: con el orden correcto, la traza dice cuál condición decidió.

## La traza de una cascada dice cuál decidió y cuáles quedaron sin evaluar

Ingreso **5 000 000** · score **600** · endeudamiento **30 %**, con el orden del comité.

| Condición | flujo |
|---|---|
| `score < 550` | falso |
| `endeudamiento > 60` | falso |
| `ingreso >= 5000000` | **verdadero**: decide aquí |
| `ingreso < 1500000` | salta: no se evalúa |
| caso por defecto | salta |

> Uno de los datos cae justo en un umbral: mire el operador de cada regla.

???
Pedir que la llenen antes de mostrarla. 5 000 000 exactos cumplen `>=` y la decisión es APROBADO PREFERENCIAL. En el material la tabla tiene nueve filas, porque lleva también las cinco asignaciones: una se ejecuta y cuatro se saltan. La diferencia entre «dio falso» y «no se evaluó» es la que permite contestarle a un cliente cuál condición lo rechazó. Transición: el otro defecto de las selectivas no es de orden.

## Debía marcar todo expediente incompleto y apenas marca nada. ¿Qué línea falla? {.pregunta tipo=E3}

```pseudo Marca de revisión manual
1  expedienteCompleto <- documentosCompletos Y referenciasVerificadas
2  marcarRevisionManual <- Falso
3  Si NO documentosCompletos Y NO referenciasVerificadas Entonces
4      marcarRevisionManual <- Verdadero
5  FinSi
```

::: respuesta
La **3**, negación mal distribuida: solo marca a los que no traen ni documentos ni referencias. Lo seguro era `Si NO expedienteCompleto`.
:::

???
La política: un expediente pasa a trámite automático solo si tiene documentos completos y referencias verificadas. Revisión manual es la negación de eso, y al negar una conjunción el conector cambia. La línea 1 está bien: guarda la política en una variable, porque una condición es un valor. En el material el bloque lleva `Inicio` y tres comentarios, y la línea del error es la 7; aquí, sin ellos y numerado, es la 3. Por qué conviene la cascada frente a la versión anidada lo trabaja el comparador de la sección 4. Transición: a veces la cascada cuenta la historia mal.

# Selectiva múltiple {seccion=cap5}

> La escala de comisiones tiene doce tramos y vive en doce condiciones anidadas. ¿Cuándo deberían ser un `Segun`, y cuándo el `Segun` no puede?

???
Para añadir un tramo hay que contar cierres de bloque. Y uno de los cuatro lenguajes no sabe comparar rangos y obliga a volver a la cascada.

## Una sola variable y varios valores conocidos: eso dice un `Segun` {columnas=3:2}

```pseudo Cuota de manejo según el tipo de cuenta
tipoCuenta <- "AHORROS"
Segun tipoCuenta Hacer
    Caso "AHORROS":
        cuota <- 8500
    Caso "CORRIENTE":
        cuota <- 21000
    Caso "NOMINA":
        cuota <- 0
    DeOtroModo:
        cuota <- 12000
FinSegun
Escribir "Cuota de manejo: ", cuota
//> Cuota de manejo: 8500
```

|||

```r En R es una función
cuota <- switch(tipo_cuenta,
  AHORROS   = 8500,
  CORRIENTE = 21000,
  NOMINA    = 0,
  12000)
```

Devuelve un valor; el último argumento, sin nombre, es el caso por defecto.

???
La cascada también funciona aquí, pero repite el nombre de la variable en cada rama y deja al lector comprobando que siempre es la misma. Con un valor categórico los cuatro lenguajes se parecen: `match` en Python, `Select Case` en VBA. `match` existe desde Python 3.10. Las cuotas son inventadas. Se quitaron `Inicio`, `Fin` y las líneas en blanco; del bloque de R, la asignación inicial, los comentarios y la escritura. Transición: una escala tarifaria no clasifica por valores, sino por tramos.

## Con tramos, los cuatro lenguajes dejan de parecerse {fuente="la guarda de Python: Python Software Foundation (2026), §8.6.2"}

| Lenguaje | Forma | ¿Admite rangos? |
|---|---|---|
| Pseudocódigo | `Segun … Caso` | Sí, por convención de notación: `Caso 1..100000` |
| VBA | `Select Case` | **Sí:** `Case 1 To 100000` |
| Python | `match … case` | Con **guarda**: `case m if 1 <= m <= 100_000` |
| R | `switch` | **No.** Iguala valores: hay que volver a la cascada |

???
En Python el caso lleva una condición tras el `if`, y solo se elige si resulta verdadera. No es la condición guardia de la sección 1: allá un operando protege al que viene detrás; aquí la condición acompaña a un caso. `1 <= m <= 100_000` es una comparación encadenada propia de Python: en R es un error de sintaxis y en VBA se ejecuta y da siempre True, sin aviso. `switch` no está incompleto: resuelve otro problema. El capítulo 6, dedicado a VBA, vuelve sobre `Select Case`. Transición: dos versiones de la misma escala.

## Un ajuste de 7 500 000 y una devolución de −50 000. ¿Qué tarifa asigna cada versión? {.pregunta tipo=E4 columnas=1:1}

```pseudo Versión A · Segun por tramos
Segun monto Hacer
    Caso 1..100000:
        tarifa <- 2500
    Caso 100001..500000:
        tarifa <- 6000
    Caso 500001..5000000:
        tarifa <- 12000
FinSegun
```

|||

```pseudo Versión B · cascada
Si monto <= 100000 Entonces
    tarifa <- 2500
Sino Si monto <= 500000 Entonces
    tarifa <- 6000
Sino Si monto <= 5000000 Entonces
    tarifa <- 12000
Sino
    tarifa <- 25000
FinSi
```

::: respuesta
La **A** no asigna nada en ninguno de los dos. La **B** cobra 25 000 por el ajuste y 2 500 por la devolución. Difieren, y las dos están mal.
:::

???
Es el comparador E4 de la sección. En los bordes coinciden: 100 000, 500 000 y 5 000 000 caen en el mismo tramo. Fuera de la escala, la A no tiene caso por defecto; la B tiene un `Sino` que inventa una tarifa que la escala no tiene, y un tope sin piso: `monto <= 100000` también es cierto para un negativo. En el material hay un panel para probar ocho montos. La escala es inventada. Transición: ¿qué pasa después con una variable a la que nadie le asignó nada?

## Sin caso por defecto, el valor que no encaja no ejecuta nada, y ninguna selectiva avisa

::: tarjetas {.paso}
### VBA
La variable conserva lo que tenía: 0 si solo se declaró. La transacción **sale gratis**.
### R
`switch` devuelve **NULL**, de forma invisible. Si la variable tenía un valor, lo pierde.
### Python
La variable sigue **sin existir**. El programa se detiene más adelante, lejos del defecto.
:::

???
El de R es una pregunta E2 del material: `switch("LEASING", AHORROS = 8500, CORRIENTE = 21000)` deja `cuota` en NULL, comprobado con `is.null`. En Python el error aparece en la primera línea que usa la variable y no dice que el defecto está en el `match`; lo mismo una cascada de R sin `else` final. Pregunta del cuestionario: el banco lanza una cuenta JOVEN y el `Segun` enumeraba tres tipos «porque no hay más». Transición: entonces, ¿`Segun` o cascada?

## La pregunta que decide entre `Segun` y cascada es qué se está comparando

- **La misma variable contra valores concretos** (un tipo de cuenta, un código de producto): `Segun`.
- **Cosas distintas en cada rama** (score, endeudamiento, ingreso): cascada.
- **Tramos**: depende del lenguaje. En VBA, `Select Case … To`; en R, cascada.

???
Es el E8 de la sección. Forzar un `Segun` sobre la política de originación obligaría a inventar una variable intermedia que no significa nada. Junto con la guardia de VBA, los tramos son uno de los dos puntos del capítulo donde la estructura que conviene depende de en qué se va a escribir. Transición: y en los dos casos, una regla del curso.

## El caso por defecto se escribe siempre, aunque «no pueda pasar» {.idea}

Si la regla del negocio dice qué hacer con lo demás, lo hace. Si no lo dice, avisa: no inventa un resultado.

???
Es criterio del curso. Los doce tramos de la escala de comisiones cubrían todos los montos posibles hasta que apareció la primera devolución. En el bloque de tramos del material, el caso por defecto pone 0 como marca y escribe «Monto fuera de la escala: a revisión». Transición: dos casos del oficio.

# Casos financieros {seccion=cap6}

> Un cliente lleva ocho años en el banco, no tiene una sola mora y le acaban de negar un crédito de consumo. Llama. «El sistema dijo que no» no es una respuesta.

???
No vale enumerarle las cinco reglas: lo rechazó una, y las que venían después ni se evaluaron. El cliente es inventado.

## Score 520 y endeudamiento del 64 %: rechazado. ¿Qué se le dice al cliente? {.pregunta tipo=E7}

Su ingreso es de 3 200 000.

- **a.** Que lo rechazaron el score y el endeudamiento: el sistema encontró las dos fallas.
- **b.** Que lo rechazó el endeudamiento, la causal más grave de las dos.
- **c.** Que incumple dos de las cinco reglas y debe corregir ambas.
- **d.** Que lo decidió el score de 520, bajo el mínimo de 550; el endeudamiento no se evaluó.

::: respuesta
**d.** Que el 64 % también lo rechazaría lo sabemos nosotros leyendo la política, no el sistema, que se detuvo antes.
:::

???
Con el orden del comité. Otra cosa es el consejo: si vuelve en seis meses con el score arreglado y el endeudamiento igual, será rechazado otra vez, ahora por la segunda condición. Advertírselo es buen servicio, pero sale de leer la política, no de lo que decidió el sistema. El árbol de riesgo del material permite armar solicitantes y cambiar el orden de las reglas (sección 6). Transición: otra cascada, esta con cifras de norma.

## La retención por servicios: un umbral que se calcula antes y tres ramas {fuente="Ministerio de Hacienda y Crédito Público (2016), arts. 1.2.4.4.1 y 1.2.4.4.14; Presidencia de la República de Colombia (1989), art. 392"}

```pseudo Retención por servicios {resaltar=5-11}
uvt          <- 50000
pago         <- 3500000
esDeclarante <- Falso
baseMinima   <- 2 * uvt
Si pago < baseMinima Entonces
    retencion <- 0
Sino Si esDeclarante Entonces
    retencion <- pago * 0.04
Sino
    retencion <- pago * 0.06
FinSi
neto <- pago - retencion
Escribir "Retencion: ", retencion
//> Retencion: 210000
```

???
No se retiene sobre pagos por servicios de cuantía individual inferior a 2 UVT; «inferior» deja fuera la igualdad, y por eso el código compara con `<`. La tarifa es del 4 % si el proveedor está obligado a declarar renta y del 6 % si no. La base mínima se calcula antes de la cascada: es un dato, no una decisión. El orden importa: preguntar primero por el declarante retendría sobre pagos bajo el umbral. La UVT de 50 000 es un número redondo, no la de ningún año; en producción va en un parámetro. El material enumera los supuestos del caso (sección 6). Se quitaron `Inicio`, `Fin`, los comentarios, las líneas en blanco y la escritura del neto (3 290 000). Transición: un pago pequeño.

## Un pago de 80 000 a un declarante: `esDeclarante` vale Verdadero y no se usa

| Fila | Instrucción | flujo | retencion |
|---|---|---|---|
| 1 | `baseMinima <- 2 * uvt` | ejecuta | — |
| 2 | `Si pago < baseMinima Entonces` | **verdadero** | — |
| 3 | `retencion <- 0` | ejecuta | 0 |
| 4 | `Sino Si esDeclarante Entonces` | **salta** | 0 |
| 5 | `retencion <- pago * 0.04` | salta | 0 |
| 6 | `retencion <- pago * 0.06` | salta | 0 |

???
La base mínima es 100 000 y 80 000 no llega. `esDeclarante` es un dato correcto, cargado a tiempo, que en este pago no interviene en nada; quien lo vea en el expediente puede pensar que debió influir, y la traza es lo que permite decir que no. Falta la fila 7: el neto, 80 000. Pregunta del cuestionario: el mismo pago a un no declarante tampoco tiene retención, y no «porque no es declarante». Transición: el proveedor que llama.

## Tres pagos de 80 000 sin retención y uno de 450 000 con ella: se mira pago por pago {fuente="Ministerio de Hacienda y Crédito Público (2016), art. 1.2.4.4.1; Dirección de Impuestos y Aduanas Nacionales (2025b), num. 4"}

- El proveedor, no declarante, reclama: «facturé 690 000 y me retuvieron sobre 450 000».
- Cada pago de 80 000 queda bajo la base de 100 000: primera rama, retención cero.
- El de 450 000 llega al umbral y entra por la tercera: 6 %, **27 000**.
- Si eran cuatro servicios o uno solo partido en cuatro, la rutina no puede decirlo.

???
Es el E7 de la sección. La norma habla de la cuantía individual de cada pago, y la DIAN ha dicho que la transacción se analiza individualmente, no de forma acumulada. También ha dicho que no es válido fraccionar pagos con el único fin de evitar la retención; el material lo cita (DIAN, 2025a). Para revisar eso haría falta el total pagado al proveedor, y la rutina se ejecuta una vez por factura, sin memoria de las anteriores. La estructura selectiva no cambia: lo que falta son datos, y reunirlos es sumar, no decidir. Eso es el capítulo 5.

# Cierre y práctica {seccion=eval}

## Lo que se llevan hoy {.cierre}

- Al crédito de 40 millones lo aprobó **el orden**: la regla del ingreso iba primera, decidió ella, y las dos causales de rechazo no llegaron a evaluarse.
- En una cascada decide la primera condición que se cumple.
- `Y` va antes que `O`; al negar, el conector también cambia.
- Una línea que se salta es información: la traza anota por dónde pasó el flujo.
- El caso por defecto se escribe siempre.

???
Volver a la pregunta del principio y a lo que propusieron: no había condición mal escrita, ni dato mal cargado, ni umbral equivocado. Tres de las cuatro condiciones no llegaron a mirarse. Quien sabe decir, sobre el papel, qué decide un bloque de condiciones para un solicitante dado encuentra el defecto antes de que salga a producción.

## Para practicar: el taller y la evaluación del capítulo

- El **evaluador lógico** de la sección 1 y el **árbol de riesgo** de la sección 6: busque el solicitante al que los dos órdenes le dan respuestas contrarias.
- Las **trazas** con la columna de flujo, en las secciones 2, 3, 4 y 6.
- **Cuestionario integrador** de diez preguntas, con puntuación automática.
- En Moodle: el taller «Estructuras de Control Selectivo» y el «Formato Definición y Análisis».

???
Los ejercicios del material no piden escribir un programa desde cero; eso es el taller evaluable que el syllabus pide subir a Moodle. Cada sección enlaza su video del syllabus: selectiva simple, compuesta y múltiple. Lo que viene: el capítulo 5 rompe la otra garantía. Hasta aquí una instrucción se ejecutaba una vez o ninguna; con la repetición puede ejecutarse cientos de veces, y la pregunta pasa a ser cuántas, y cuándo para.
