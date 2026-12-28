---
modulo: ../../01_LPF_Introduccion.html
agenda: si
duracion: 90
---

<!--
  Capítulo 1 · Introducción.
  El capítulo tiene 4 horas en el syllabus; se suponen 90 minutos de exposición y el resto
  de práctica con el material (trazas, laboratorios y el cuestionario final).

  El arco:
  · La pregunta de la clase: el cierre de mes no cuadra por $4 187 y ninguno de los 840 000
    pagos está mal calculado. ¿Dónde se perdió el dinero?
  · Lo que hace falta para responderla: cómo escribe la máquina una cantidad (1), por dónde
    pasan los datos y dónde se espera (2), cómo se escriben las cuentas y las condiciones sin
    que el lenguaje las lea de otra manera (3), y qué guarda la máquina cuando se le da un
    decimal (4).
  · La respuesta, en el cierre: no hay pago culpable. El sistema recortó lo que sobraba del
    centavo en cada pago; y aparte, la máquina no guarda exactos los decimales, así que el
    dinero se guarda en centavos enteros y no se compara con igualdad exacta.

  Quedan fuera, para el material: la cifra de Swift, los métodos rápidos Bin→Hex y Bin→Oct, la jerarquía de
  abstracción, el E8 de la memoria compartida, la tabla de verdad, el cortocircuito, el VPN
  y la TIR, el scoring y el reparto de los 64 bits.
-->

## El cierre no cuadra por $4 187 y ningún pago está mal. ¿Dónde se perdió el dinero? {.gancho etiqueta="La pregunta de hoy"}

Son 840 000 pagos, cada uno bien calculado. El caso es inventado, y sus cifras también.

???
Es la apertura del capítulo. Pedir dos o tres hipótesis y anotarlas en el tablero: «un pago duplicado», «un error de digitación», «el sistema suma mal». No corregir ninguna: el cierre vuelve a ellas. Transición: para responder hay que saber primero cómo escribe la máquina una cantidad.

# Sistemas de numeración {seccion=cap1}

> Una pasarela rechaza una transacción con el código `0x0A`. El cliente está esperando. ¿Qué le dice usted?

???
El caso de la sección: nadie en el equipo sabe leer el código y cada rechazo se escala a soporte. Decir que al final de la sección lo van a leer ellos. El código es inventado, para practicar la lectura.

## Cada dígito pesa según su posición: cambia la base, no la cantidad

$$49328_{(10)} = 4\times10^4 + 9\times10^3 + 3\times10^2 + 2\times10^1 + 8\times10^0$$

::: revelar
$$10110_{(2)} = 1\times2^4 + 0\times2^3 + 1\times2^2 + 1\times2^1 + 0\times2^0 = 22_{(10)}$$
:::

> La regla es una sola: el peso es la potencia de la base.

???
Empezar por el decimal, que ya conocen, y hacerles decir el peso de cada dígito. Al revelar el binario, la misma cuenta con potencias de 2: 16 + 4 + 2. Transición: ¿y por qué la máquina usa justamente dos dígitos?

## Un transistor tiene dos estados: por eso la máquina cuenta con dos dígitos

- Encendido o apagado, voltaje alto o bajo: con eso se codifican el **1** y el **0**.
- Cada dígito binario es un **bit**; ocho bits forman un **byte**.
- Con 8 bits hay \(2^8 = 256\) combinaciones: del 0 al 255.

???
Preguntar antes de mostrar la tercera viñeta cuál es el mayor número de un byte: muchos dicen 256. Es la pregunta del mini-cuestionario de la sección 1: 256 es la cantidad de valores, 255 el mayor. Para dar escala, el material cita a Swift, que informa más de 53 millones de mensajes FIN al día (sección 1). Transición: escribir todo en binario es largo; hay dos atajos.

## El octal agrupa de a tres bits; el hexadecimal, de a cuatro

| Decimal | Binario | Octal | Hexadecimal |
|---|---|---|---|
| 5 | 0101 | 5 | 5 |
| 10 | 1010 | 12 | A |
| 15 | 1111 | 17 | F |
| 255 | 1111 1111 | 377 | FF |

> Cada dígito hexadecimal equivale a cuatro bits.

???
Las letras de la A a la F son los valores del 10 al 15; no hay dígito para el 16. Hacer notar que FF son ocho unos. Los métodos rápidos de agrupar bits están en el material (sección 1, «Conversión entre bases»). Transición: de binario a decimal ya se sabe; falta el camino contrario.

## De decimal a binario: dividir entre 2 y leer los residuos al revés {columnas=1:1}

```pseudo Pseudocódigo {resaltar=7}
Inicio
    numero  <- 22
    binario <- ""

    Mientras numero > 0 Hacer
        residuo <- numero MOD 2
        binario <- Concatenar(residuo, binario)
        numero  <- numero DIV 2
    FinMientras

    Escribir binario
    //> 10110
Fin
```

|||

```python Python {resaltar=6}
numero  = 22
binario = ""

while numero > 0:
    residuo = numero % 2
    binario = str(residuo) + binario
    numero  = numero // 2

print(binario)
#> 10110
```

???
Es el primer bloque de código del curso: leerlo en voz alta, línea por línea. Señalar la línea resaltada: el residuo nuevo va DELANTE del acumulado. Y el lema: es el mismo programa, cambia el acento. Se quitó el comentario inicial de los dos bloques; R y VBA están en el material. Transición: ahora lo ejecutan ustedes, a mano.

## El ciclo arranca con `numero = 22`. ¿Qué vale cada variable al terminar cada vuelta? {.pregunta tipo=E1}

| Vuelta | numero | residuo | binario |
|---|---|---|---|
| 1.ª | 11 | ? | ? |
| 2.ª | 5 | ? | ? |
| 3.ª | 2 | ? | ? |

::: respuesta
Residuos **0, 1, 1**; binario **0**, **10**, **110**. Faltan dos vueltas: residuo 0 y 1, y queda **10110**. El ciclo termina cuando `numero` llega a 0, no a 1.
:::

???
Tres minutos en papel. El residuo se calcula ANTES de dividir. Después, la pregunta E2 del material en voz alta: si el residuo se añadiera al final, ¿qué imprime? 01101, que vale 13: el programa no falla, no avisa y entrega otro número. Transición: con esto ya se puede leer el código de la pasarela.

## `0x0A` son dos dígitos, y cada uno son cuatro bits: `0000 1010` {columnas=1:1}

El manual guarda el motivo del rechazo en un byte. Un 1 significa «sí».

- **Bit 0:** fondos insuficientes
- **Bit 1:** supera el límite diario
- **Bit 2:** tarjeta vencida
- **Bit 3:** comercio no habilitado

|||

1. **`0x`** avisa que lo que sigue está en hexadecimal.
2. **`0`** es `0000` y **`A`** es `1010`: el byte es `0000 1010`.
3. Contando desde la derecha y desde 0, están encendidos **el 1 y el 3**.

> Supera el límite diario y el comercio no está habilitado.

???
El caso de la apertura de la sección, resuelto. Escribir el byte en el tablero y numerar los bits de derecha a izquierda, empezando en 0: es donde se equivocan. Dos motivos en un solo código, y ninguna llamada a soporte. Transición: otro código, ahora ustedes.

## Otra transacción vuelve con `0x05`. ¿Qué hay que decirle al cliente? {.pregunta tipo=E7}

- **a.** Fondos insuficientes y tarjeta vencida.
- **b.** Supera el límite diario y el comercio no está habilitado.
- **c.** Lo mismo que con `0x0A`: los dos tienen dos banderas encendidas.
- **d.** Cinco motivos de rechazo a la vez.

::: respuesta
**a.** 5 es `0101`: encendidos los bits 0 y 2. Importa **cuáles** banderas están encendidas, no cuántas.
:::

???
Es la última pregunta del mini-cuestionario de la sección 1. La opción b sale de numerar los bits desde la izquierda; la d, de creer que el dígito cuenta banderas. Pedir que voten antes de revelar. El punto clave de la sección: cada dígito hexadecimal son cuatro bits, y los bits se cuentan desde la derecha y desde cero. Transición: ya se sabe cómo se escribe un dato; ahora, por dónde pasa.

# Estructura del computador {seccion=cap2}

> El reporte de cartera tarda cuarenta minutos. Le pusieron más memoria y siguió tardando cuarenta. ¿Dónde está la espera?

???
El analista pidió además un computador nuevo y bajó a treinta y ocho minutos. Preguntar al grupo qué habrían comprado ellos. Transición: sin saber por dónde pasan los datos solo se puede comprar a ciegas.

## Cinco unidades y unos buses: instrucciones y datos comparten la misma memoria {.plena fuente="elaboración propia a partir de Matthews et al. (2020), §5.2"}

![Arquitectura de Von Neumann](recursos/cap01/cap2-1.svg)

???
Recorrer el diagrama: procesamiento y control forman la CPU; memoria, entrada y salida; los buses las conectan. Lo que hay que subrayar: el programa también está en la memoria, junto a los datos. El cajero automático del material sirve de imagen: lector y teclado de entrada, pantalla y dispensador de salida. En el material el diagrama es interactivo. Transición: ¿y qué hacen juntas esas unidades?

## La máquina repite el mismo ciclo de cuatro pasos, instrucción tras instrucción {fuente="adaptado de Matthews et al. (2020), §5.2"}

::: flujo {.paso}
1. **Captar** — la unidad de control lee de la memoria la siguiente instrucción
2. **Decodificar** — interpreta qué operación es y dónde están sus operandos
3. **Ejecutar** — la ALU realiza la operación
4. **Almacenar** — la unidad de control escribe el resultado en la memoria
:::

???
El computador no «piensa»: repite esto hasta que el programa termina. Revelar los pasos uno a uno y preguntar, antes del tercero, qué unidad hace la cuenta. Transición: se puede ver completo con una memoria de cuatro celdas.

## Una memoria de cuatro celdas basta para ver el ciclo completo

```pseudo La máquina de cuatro celdas {resaltar=7-10}
Inicio
    memoria[0] <- 42        // codigo de operacion: SUMAR
    memoria[1] <- 100       // primer operando
    memoria[2] <- 50        // segundo operando
    memoria[3] <- 0         // aqui ira el resultado

    instruccion <- memoria[0]                   // CAPTAR
    Si instruccion = 42 Entonces                // DECODIFICAR
        resultado  <- memoria[1] + memoria[2]   // EJECUTAR
        memoria[3] <- resultado                 // ALMACENAR
    FinSi

    Escribir memoria[3]
    //> 150
Fin
```

???
La máquina es inventada: el 42 que significa «sumar» va en decimal para que se lea. Nada distingue la celda 0, que guarda una instrucción, de la 1, que guarda un monto: eso es el programa almacenado. En R la misma celda es la 1, porque sus vectores empiezan en 1 (está en el material). Se quitó el comentario inicial del bloque. Transición: leer de la memoria cuesta; ¿cuántas veces conviene hacerlo?

## Las dos liquidan los intereses de doce cuotas. ¿En qué se diferencian? {.pregunta tipo=E4 columnas=1:1}

```pseudo Versión A
total <- 0
Para i <- 1 Hasta 12 Hacer
    total <- total + cuota[i] * memoria[0]
FinPara
Escribir total
```

|||

```pseudo Versión B
tasa  <- memoria[0]
total <- 0
Para i <- 1 Hasta 12 Hacer
    total <- total + cuota[i] * tasa
FinPara
Escribir total
```

::: respuesta
Dan el mismo total, pero la A lee doce veces un dato que la B lee una sola vez.
:::

???
Es el comparador de la sección 2. Los distractores que salen en voz alta: «hacen el mismo trabajo» y «la B da otro total». La tasa no cambia dentro del ciclo, así que el resultado es idéntico. Con doce cuotas y el dato en la memoria principal la diferencia no se nota. Transición: se nota cuando el dato está más lejos, y hay una tabla que dice cuánto.

## Cuánto tarda en llegar un dato depende de dónde esté {fuente="adaptado de Matthews et al. (2020), §11.2: estación de trabajo típica de 2020"}

| Dónde está el dato | Latencia aproximada |
|---|---|
| Registro de la CPU | menos de 1 ns |
| Caché de la CPU | 5 ns |
| Memoria principal | 100 ns |
| Disco de estado sólido | 0,1 a 1 ms |
| Disco duro tradicional | 5 a 10 ms |
| Servidor remoto, por la red | 20 a 200 ms |

???
Un milisegundo son un millón de nanosegundos. Entre la memoria principal y un disco duro tradicional hay de 50 000 a 100 000 veces. Preguntar dónde creen ahora que estaban los cuarenta minutos.

## El reporte le pedía al disco, en cada fila, la tasa del día: un dato que no cambiaba {.dato cifra="40 min"}

240 000 créditos × 0,01 s por lectura = 2 400 s

???
El caso de la apertura de la sección, resuelto: era la versión A del ejercicio, con el dato en un disco duro tradicional, a unos 10 ms por lectura. Más RAM no cambió nada, porque el programa no esperaba a la RAM. Con la tasa leída una vez, antes del ciclo, la espera desaparece: no hizo falta comprar nada. Las cifras del caso son inventadas.

## Lo que no cambia dentro de un ciclo se lee una sola vez, fuera {.idea}

Un programa lento espera por cálculo, por entrada y salida o por memoria. Saber por cuál dice qué arreglar.

???
Para cerrar la sección, la pregunta del cajero que tarda 15 segundos (mini-cuestionario de la sección 2): espera la respuesta del sistema central, que llega por la red. Transición: ya hay datos y máquina; faltan los verbos.

# Operadores {seccion=cap3}

> Once créditos se desembolsaron a personas con score por debajo de 400. La política estaba bien escrita en el acta, y en el sistema, palabra por palabra. ¿Qué faltaba?

???
La política: score mínimo y además ingresos altos o codeudor. Dejar la pregunta abierta; la respuesta llega con el ejercicio de diagnóstico. El caso y sus reglas son inventados para practicar.

## Cuatro operaciones se escriben igual en los cuatro lenguajes; estas tres, no

| Operación | Pseudocódigo | Python | R | VBA | Ejemplo | Resultado |
|---|---|---|---|---|---|---|
| División entera | `DIV` | `//` | `%/%` | `\` | `100000 DIV 3` | 33333 |
| Residuo | `MOD` | `%` | `%%` | `Mod` | `100000 MOD 3` | 1 |
| Potencia | `^` | `**` | `^` | `^` | `(1 + 0.5) ^ 2` | 2.25 |

> La suma, la resta, la multiplicación y la división llevan el mismo símbolo en los cuatro.

???
La tabla completa de siete filas está en el material, con el bloque que las ejecuta. Leer los ejemplos como una hoja de liquidación: las partes enteras que salen al repartir entre tres, lo que sobra, y un capital que crece dos periodos al 50 %. Transición: el residuo parece el menos útil de los tres.

## El residuo sirve más de lo que parece

- `n MOD 2 = 0` dice si un número es par.
- `monto MOD 10000` es lo que sobra al entregar un retiro en billetes de $10 000.
- `dia MOD 30` da la posición del día, de 0 a 29, en un ciclo de facturación de treinta días.

???
Pedir un cuarto uso al grupo. Ya lo usaron hoy: `numero MOD 2` sacaba cada bit. Transición: las cuentas producen números; las comparaciones, respuestas de sí o no.

## El signo `=` no significa lo mismo en los cuatro lenguajes {columnas=1:1}

| Significado | Pseudocódigo | Python y R | VBA |
|---|---|---|---|
| Igual a | `=` | `==` | `=` |
| Distinto de | `<>` | `!=` | `<>` |

`>`, `<`, `>=` y `<=` se escriben igual en los cuatro.

|||

::: warn [Desde el primer día]
`saldo = 0` pone el saldo en cero en Python, y en pseudocódigo pregunta si ya está en cero.
:::

En el pseudocódigo, `<-` **asigna** y `=` **compara**.

???
En VBA el mismo `=` hace las dos cosas: asigna cuando abre una instrucción y compara dentro de una expresión. Es el error más frecuente de las primeras semanas. Transición: una regla de negocio casi nunca es una sola comparación.

## Tres operadores combinan condiciones en una regla de negocio

::: tarjetas
### Y
Verdadero cuando **las dos** condiciones lo son.

`score >= 680 Y ingresos > 2 * smmlv`
### O
Verdadero cuando **al menos una** lo es.

`tiene_codeudor O tiene_garantia`
### NO
Verdadero cuando la condición es **falsa**.

`NO en_lista_restrictiva`
:::

???
En Python son `and`, `or`, `not`; en R, `&&`, `||`, `!`; en VBA, `And`, `Or`, `Not`. Las tablas de verdad y el cortocircuito están en el material (sección 3, apartado 3): VBA evalúa siempre los dos lados, y eso vuelve en el capítulo 4. Las reglas son inventadas. Transición: si una expresión mezcla varios, ¿cuál se resuelve primero?

## Una expresión no se evalúa en el orden en que está escrita

::: flujo
1. **Paréntesis** — siempre primero
2. **Potencia, y después el signo** — `^`, `-x`
3. **Multiplicar y dividir, y después sumar y restar** — `* / DIV MOD`, luego `+ -`
4. **Comparaciones** — `= <> < <= > >=`
5. **`NO`, después `Y`, después `O`** — los lógicos, al final
:::

???
Es la tabla de precedencia del pseudocódigo del curso, en nueve filas en el material; aquí va agrupada en el mismo orden. Lo que importa para el caso de los créditos: `Y` se resuelve antes que `O`. Transición: los cuatro lenguajes siguen casi la misma tabla. Casi.

## ¿Cuánto da `2 * 7 MOD 4 * 3` en Python, en R y en VBA? {.pregunta tipo=E2}

En pseudocódigo, `MOD` tiene la misma prioridad que `*` y se va de izquierda a derecha: da **6**.

::: respuesta
**6** en Python, **18** en R y **2** en VBA. R resuelve el residuo antes que `*`; VBA, después. Con paréntesis, `(2 * 7) MOD (4 * 3)` da **2** en los cuatro.
:::

???
Dejar que calculen primero el 6 a mano: 14 MOD 4 = 2, por 3. Después pedir apuestas para R y VBA. La otra fila que cambia son dos potencias seguidas: `2 ^ 3 ^ 2` da 512 en Python y R y 64 en VBA. Está ejecutado en el material («Una expresión, tres respuestas»). Transición: con todo esto se puede leer una regla de crédito entera.

## Se cumplen dos condiciones de tres, y el crédito se niega

```pseudo Evaluación de un crédito de libre inversión {resaltar=7-9}
Inicio
    score      <- 720
    ingresos   <- 3500000
    solicitado <- 15000000
    codeudor   <- Falso

    cuota_estimada <- solicitado * 0.02
    aprobado <- (score >= 680) Y (ingresos > cuota_estimada)
                Y ((ingresos > 5000000) O codeudor)

    Escribir aprobado
    //> Falso
Fin
```

???
Un aritmético calcula la cuota, tres relacionales comparan y tres lógicos combinan. Evaluar en voz alta: 720 ≥ 680, sí; 3 500 000 > 300 000, sí; falla el respaldo. El E7 del material: ese «Falso» no dice que el cliente sea mal pagador, dice que se aprueba si presenta un codeudor. Se quitó el comentario inicial y la condición va partida en dos líneas para que quepa; en el material es una sola. Transición: los paréntesis de la última condición no sobran. Miren qué pasa sin ellos.

## Con un score de 300 y un codeudor, este algoritmo aprueba. ¿En qué línea está el error? {.pregunta tipo=E3}

```pseudo El crédito que se aprueba solo
Inicio
    // Aprueba si el score alcanza Y ademas hay respaldo
    Leer score, ingresos, codeudor
    aprobado <- score >= 680 Y ingresos > 5000000 O codeudor
    Escribir aprobado
Fin
```

::: respuesta
Línea 4, error de **precedencia**: `Y` se resuelve antes que `O`, así que basta el codeudor. Son los once créditos de la apertura.
:::

???
Es el algoritmo que desembolsó los once créditos. No hay error de sintaxis ni de tipo: devuelve un Verdadero perfectamente válido, y el defecto solo aparece en una auditoría. La expresión correcta lleva los paréntesis alrededor de la `O`.

## Ante la duda, paréntesis: no cuestan nada y quitan la ambigüedad {.idea etiqueta="Regla de oro"}

En este curso se escriben siempre cuando se mezcla el residuo o la división entera con `*` o `/`, y cuando se encadenan dos potencias.

???
Son los dos casos en que los lenguajes no se ponen de acuerdo. La aplicación al VPN y a la TIR, y el modelo de scoring, quedan para leer en el material. Transición: queda la parte más incómoda de la pregunta de hoy.

# Reales y error de redondeo {seccion=cap4}

> Tres números que cualquiera sumaría de memoria, y una máquina que responde que no.

???
Volver al descuadre de $4 187. Antes de decidir cómo redondear hay que saber qué guarda la máquina.

## ¿Qué escribe este programa? {.pregunta tipo=E2}

```pseudo Un décimo más dos décimos
Inicio
    a <- 0.1
    b <- 0.2

    Si a + b = 0.3 Entonces
        Escribir "Iguales"
    Sino
        Escribir "Distintos"
    FinSi
Fin
```

::: respuesta
**Distintos.** La máquina no guarda 0,1 exacto.
:::

???
Pedir que voten a mano alzada; casi todos dicen «Iguales». No explicar todavía: la siguiente diapositiva lo muestra ejecutado. Se quitó el comentario inicial del bloque.

## Python muestra el error; R lo esconde {columnas=1:1}

```python Python
a = 0.1
b = 0.2

print(a + b)
#> 0.30000000000000004
print(a + b == 0.3)
#> False
```

|||

```r R
a <- 0.1
b <- 0.2

cat(a + b, "\n")
#> 0.3
cat(sprintf("%.20f\n", a + b))
#> 0.30000000000000004441
cat(a + b == 0.3, "\n")
#> FALSE
```

???
Si hay tiempo, ejecutarlo en vivo. R imprime por defecto siete cifras significativas: mostrar y guardar son dos cosas. Que no se vea no significa que no esté. Se quitaron los dos comentarios del bloque de R. Transición: ¿por qué pasa?

## 0,1 no cabe exacto en base 2, igual que un tercio no cabe en base 10 {fuente="Python Software Foundation (2026), «Floating-Point Arithmetic: Issues and Limitations», cap. 15"}

- La máquina guarda los reales como fracciones en **base 2**.
- Un tercio en base 10 es 0,333… y hay que cortarlo; un décimo en base 2, también.
- Se guarda **el número más cercano que sí se puede representar**, y no se avisa de nada.
- **0,5** y **0,25** sí se guardan exactos: son un medio y un cuarto.

???
El error no nace en la suma: nace antes, en la representación. El laboratorio del material («Qué guarda la máquina de verdad») muestra los 64 bits: abrirlo y probar 0,25, 0,5, 0,1 y 0,07. Transición: si no se puede guardar 0,1, ¿cómo se guarda el dinero?

## El dinero se guarda de forma que la igualdad vuelva a ser exacta

| Estrategia | En qué consiste | Dónde se usa |
|---|---|---|
| **Centavos enteros** | Guardar 150 000 en vez de 1 500,00 | La recomendada en este curso |
| **Punto fijo** | Decimales fijos, entero por dentro | `Currency` de VBA |
| **Decimal exacto** | Aritmética en base 10 | `decimal.Decimal` de Python |
| **Tolerancia** | ¿La diferencia es menor que un umbral? | Cálculos intermedios, nunca un saldo |

???
`Currency` guarda cuatro decimales como un entero con escala de 10 000: por eso el capítulo 6 declarará los importes así, y no es un capricho de Excel. La tolerancia arregla la comparación, no la causa. Transición: un algoritmo que no lo sabía.

## Siempre imprime DESCUADRE. ¿En qué línea falla? {.pregunta tipo=E3 columnas=3:2}

```pseudo Conciliación de cien centavos
Inicio
    // Concilia 100 movimientos de un centavo
    esperado <- 1.00
    suma     <- 0.0
    Para i <- 1 Hasta 100 Hacer
        suma <- suma + 0.01
    FinPara
    Si suma = esperado Entonces
        Escribir "Conciliado"
    Sino
        Escribir "DESCUADRE"
    FinSi
Fin
```

|||

Los cien movimientos de un centavo están bien. El total esperado, también.

::: respuesta
Línea 8, error de **representación**: se exige igualdad exacta entre dos decimales.
:::

???
El comentario del bloque va acortado; el número de línea es el del material. No pierde dinero: pierde tiempo y confianza. El equipo aprende a ignorar la alarma, y ese es el día en que un descuadre de verdad pasa inadvertido. Transición: y ahora sí, los $4 187.

## Es lo que le falta, en promedio, a cada uno de los 840 000 pagos {.dato cifra="$0,005"}

4 187 ÷ 840 000 ≈ 0,005 pesos: medio centavo por pago.

???
Lo primero es dividir. La división sola no prueba nada, pero el enunciado dijo que cada pago está bien calculado. Medio centavo es lo que se pierde, en promedio, al recortar los decimales que sobran en vez de redondearlos: 840 000 × 0,005 = 4 200, casi la cifra del cierre. Es la firma de un problema sistemático de redondeo. La representación en base 2, sola, deja diferencias en el decimosexto decimal, no de centavos.

## Nunca compare con igualdad exacta dinero guardado en reales {.idea}

Un descuadre de centavos repartido entre todos es redondeo; uno en el decimosexto decimal es representación; uno de $1 250 000 en una cuenta es un dato equivocado.

???
Es la última pregunta del mini-cuestionario de la sección 4, dicha como regla: el tamaño y la forma del descuadre dicen dónde buscar.

# Cierre y práctica {seccion=eval}

## Lo que se llevan hoy {.cierre}

- **No hay pago culpable**: el sistema recortó lo que sobraba del centavo en cada pago, en vez de redondear una vez al final.
- Aparte, la máquina no guarda exactos los decimales: el dinero va en **centavos enteros**.
- Una cantidad es la misma en cualquier base, y un código en hexadecimal se lee bit a bit.
- Lo que no cambia dentro de un ciclo se lee una sola vez, fuera.
- Ante la duda, **paréntesis**.

???
Volver a la pregunta del principio y a las hipótesis del tablero: ninguna de «un pago mal» sirve, porque no existe. No había que auditar 840 000 registros: había que revisar cómo se guardan los importes y en qué momento se redondea.

## Para practicar: la evaluación del capítulo

- **Emparejar** cada concepto con el lugar donde aparece en el trabajo con dinero.
- **Convertir** entre bases, en papel: 42, 1101 en binario y A3 en hexadecimal.
- **Cuestionario integrador** de diez preguntas, con puntuación automática.
- Las tres **trazas** del capítulo, a mano y antes de ver la respuesta.

???
Está en la última lección del material («Evaluación y glosario»). Insistir en responder antes de ver las soluciones: reconocer la respuesta escrita es fácil; producirla es lo que se evalúa. Lo que viene: el capítulo 2 pasa de la máquina al método.
