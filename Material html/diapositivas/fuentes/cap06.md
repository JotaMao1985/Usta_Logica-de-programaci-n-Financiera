---
modulo: ../../06_LPF_Entorno_VBA.html
agenda: si
duracion: 90
---

<!--
  Capítulo 6 · Entorno de programación VBA.
  El capítulo tiene 12 horas en el syllabus; se suponen 90 minutos de exposición y el resto
  de práctica con Excel abierto y con el material (el mapa de objetos, la gráfica de tiempos,
  el simulador del paso a paso, las trazas, el cuestionario y el juego de Moodle). Si se
  reparte en dos sesiones, el corte natural está entre las secciones 4 y 5.

  En este capítulo el lenguaje que se proyecta es VBA: el capítulo lo pone al frente y deja
  el pseudocódigo en segundo plano. El pseudocódigo aparece solo donde se traduce.

  El arco:
  · La pregunta de la clase: una analista hereda un libro con una rutina de once líneas que
    informa 4 meses y un saldo de −150 000. Nadie le pide escribir una macro: le piden decir
    si esas cifras están bien.
  · Lo que hace falta para responderla: saber qué preguntas deja la rutina (1), dónde está y
    cómo se ejecuta (2), qué hacen Sub, Dim y Option Explicit (3), qué guarda cada tipo (4),
    cómo llega un dato de la hoja (5), cómo se sigue una rutina instrucción por instrucción
    (6) y qué pasa cuando se detiene sola (7).
  · La respuesta, en el cierre: la rutina hizo lo que dice su código. El saldo se volvió
    negativo en la cuarta resta, porque la condición se pregunta antes: el cuarto abono cobró
    150 000 de más. El editor muestra lo que pasó; decidir si debía pasar le toca a quien lee.

  Quedan fuera, para el material: el E8 del pseudocódigo, la pregunta de la columna del 4,
  el «ordene los pasos», el E3 de los tres abonos, `Select Case` con sus tres formas de
  caso, `Const`, `InputBox` y `MsgBox`, la comparación de tipos en los cuatro lenguajes,
  `Round` y `Format`, `Variant` ejecutado, el E3 del CDT, el E8 de Currency o Double, el
  mapa de objetos, la hoja con nombre, el ciclo que recorre filas, la rutina de los cinco
  viajes, la traza del `Select Case`, `On Error Resume Next` ejecutado, el error 13, el
  emparejamiento y el glosario.
-->

## La macro informa 4 meses y un saldo de −150 000. ¿Están bien esas cifras? {.gancho etiqueta="La pregunta de hoy"}

Una analista hereda un libro de Excel con una rutina de once líneas, para un acuerdo de pago de 1 850 000 en abonos de 500 000. Nadie le pide escribir una macro nueva. El caso es inventado.

???
Es la apertura del capítulo. Para responder tiene que encontrar la rutina, ejecutarla y seguirla instrucción por instrucción. Preguntar qué haría primero cada uno, y si la cifra les parece bien o mal a simple vista. Anotarlo. La rutina es la que trazaron a mano en el capítulo 5. Transición: llevan cinco capítulos leyendo VBA sin haberlo visto correr.

# Por qué VBA {seccion=cap1}

> Usted lleva cinco capítulos leyendo VBA. ¿Dónde se escribe, quién lo ejecuta y cómo se le mira por dentro mientras corre?

???
En el capítulo 5 un analista pasó a Python una macro de Excel y el sistema emitió once cuotas en vez de doce. Aquel caso se miró desde Python; la macro quedó fuera de cuadro. Este capítulo abre ese editor. No enseña un algoritmo nuevo: enseña el lugar donde viven los que ya conocen.

## Usted ya leyó esta rutina. Cada parte deja una pregunta que nadie respondió {columnas=3:2}

```vba La rutina del libro heredado
Sub OtroAcuerdo()
    Dim saldo As Currency, abono As Currency, meses As Integer
    saldo = 1850000
    abono = 500000
    meses = 0
    Do While saldo > 0
        saldo = saldo - abono
        meses = meses + 1
    Loop
    Debug.Print meses, saldo
End Sub
```

|||

- ¿En qué ventana se escribe, y dónde aparece lo que imprime? **(2)**
- ¿Qué hace `Dim`, y por qué `Currency`? **(3 y 4)**
- ¿Cómo llegan los datos desde una celda? **(5)**
- ¿Cómo se ve correr, vuelta por vuelta? **(6)**
- ¿Qué pasa cuando falla? **(7)**

???
Es la rutina de la sección 2 del capítulo 5, sin cambiar una letra. Todo algoritmo de los capítulos 1 a 5 traía una pestaña de VBA: en esos cinco capítulos `Currency` aparece 155 veces y `Debug.Print`, 147. Los números entre paréntesis son las secciones de hoy. Todo lo que el capítulo dice haber visto se vio en Excel 16.115 para Mac, con los menús en inglés; donde algo no se pudo comprobar, lo dice. Transición: ¿y qué pide el syllabus con todo esto?

## El resultado de aprendizaje pide «interpretar» el lenguaje. ¿Qué tarea se le parece más? {.pregunta tipo=E8}

- **a.** Escribir desde cero una macro que calcule la cuota de un crédito.
- **b.** Seguir una rutina que escribió otra persona y decir qué hace.
- **c.** Aprender de memoria los atajos de teclado del editor de VBA.
- **d.** Pasar a Python una rutina que hoy está escrita en VBA.

::: respuesta
**b.** Leer una rutina, seguirla y diagnosticarla. Por eso ningún ejercicio del capítulo pide escribir una macro.
:::

???
Es la primera pregunta del cuestionario del capítulo. El RA2 dice: «Interpreta el lenguaje de programación utilizado por las empresas del sector financiero que son intensivos en tecnología». No nombra el lenguaje; lo nombran los contenidos del syllabus. A juicio del docente hay tres razones para estudiar VBA, y ninguna es que sea el mejor lenguaje: el código queda junto a los datos, no hay que instalar nada aparte, y una macro ajena se puede abrir y seguir. El syllabus no dice cuántas entidades lo usan, y el material tampoco. El syllabus lista los arreglos antes que este contenido; el material los invierte. Transición: abrir el editor.

# El editor de VBA {seccion=cap2}

> Le reenvían `Acuerdos.xlsm`: «la macro ya calcula los meses, solo córrala». Las celdas son números, no fórmulas. Hay una sola hoja. La macro no aparece por ninguna parte.

???
Y sin embargo está dentro de ese archivo. Al abrirlo, Excel mostró una advertencia sobre macros: no es un error, y la sección 7 vuelve sobre ella. La analista, el libro y la nota son inventados.

## El código de un libro vive en un módulo de su proyecto, y se ve en el editor {fuente="Microsoft (2018k), párrafo inicial; Microsoft (2018g), párrafo inicial; Microsoft (2026b), pestaña macOS"}

| Zona del editor | Qué muestra |
|---|---|
| Explorador de proyectos | El libro como proyecto: sus hojas, `ThisWorkbook` y los módulos |
| Ventana de código | El código de un módulo; arriba, la lista de sus procedimientos |
| Inmediato | Lo que escribe `Debug.Print`; también ejecuta una línea suelta |
| Locales | Las variables mientras la rutina corre |
| Propiedades | Con un módulo seleccionado, solo su nombre |

> Se abre desde Excel con `Tools › Macro › Visual Basic Editor`; en Mac, también con Opción+F11.

???
El editor es una ventana aparte, con su propia barra de menús. Ahí es donde la analista tendría que buscar su macro: en el proyecto `VBAProject`, carpeta `Modules`, y no en las celdas. En Windows el atajo es Alt+F11; si en un Mac una tecla de función no responde, hay que pulsar también Fn, y por eso el capítulo da cada paso por el menú. Las ventanas que no estén a la vista se abren desde `View`. El material trae un esquema de las cinco zonas con los rótulos de la pantalla (sección 2); conviene mostrarlo en Excel. Transición: escribir y ejecutar.

## Se ejecuta el procedimiento donde está el cursor, no el módulo entero {columnas=1:1 fuente="Microsoft (2026a), Formatos de archivo de Excel"}

```text El explorador de proyectos
VBAProject (Book1)
  Microsoft Excel Objects
    Sheet1 (Sheet1)
    ThisWorkbook
  Modules
    Module1
```

|||

- `Insert › Module` crea un módulo vacío y abre su ventana de código.
- Con el cursor entre `Sub` y `End Sub`: `Run › Run Sub/UserForm`. El menú muestra F5.
- El libro se guarda como **`.xlsm`**: un `.xlsx` no puede almacenar código de macros.

???
Hacerlo en vivo con `OtroAcuerdo`. Si las órdenes salen en gris: al preparar el capítulo, con el cursor en la ventana Inmediato, `Debug › Step Into` aparecía deshabilitada, y volvió al abrir el módulo con doble clic en el explorador. Según Microsoft, al guardar un libro con macros Excel pregunta en qué formato; esa página no menciona Mac y en el Excel del capítulo el guardado no se probó. Transición: ejecútela dos veces.

## Inmediato está vacía y `OtroAcuerdo` se ejecuta dos veces seguidas. ¿Qué queda escrito? {.pregunta tipo=E2}

- **a.** Una línea, con 4 y −150000: la segunda ejecución reemplaza la primera.
- **b.** Dos líneas iguales, con 4 y −150000.
- **c.** Dos líneas distintas: 4 y −150000, y luego 8 y −300000.
- **d.** Una línea y un mensaje de error: no se puede ejecutar dos veces.

::: respuesta
**b.** La rutina empieza otra vez desde su primera línea; la ventana Inmediato no se borra entre una ejecución y la otra.
:::

???
Es el E2 de la sección; así quedó en Excel. Son dos cosas distintas: las variables locales de un `Sub` no conservan su valor de una llamada a la siguiente, y la ventana conserva lo escrito. La ventana Inmediato tiene un segundo uso: se escribe una línea y se pulsa Entrar; a `Print 1850000 - 500000` respondió 1350000. Transición: ¿y ese hueco entre el 4 y el saldo?

## El espacio lo trae el número; la coma salta a la zona de impresión siguiente {columnas=3:2 fuente="Microsoft (2018r), Sintaxis; Microsoft (2026d), §5.4.5.8"}

```vba Cómo separa los datos Debug.Print
meses = 4
saldo = -150000
Debug.Print meses; saldo
'>  4 -150000
Debug.Print meses, saldo
'>  4            -150000
Debug.Print "Meses:"; meses
'> Meses: 4
Debug.Print saldo; "pesos"
'> -150000 pesos
```

|||

- El **punto y coma** no añade nada.
- Un **número** se escribe con un espacio delante y otro detrás.
- La **coma** avanza a la zona siguiente: empiezan en las columnas 1, 15, 29…

???
Es por lo que la salida de VBA traía espacios que las de Python y R no tenían. El espacio del principio apareció con el 4 y no con el saldo negativo, aunque la especificación no hace esa excepción. Con la coma, el signo del saldo quedó en la columna 15: es el hueco de `OtroAcuerdo`. Cuarta regla, que no se ve aquí: la ventana usa el separador decimal de la configuración regional; el Excel del capítulo escribió 916799,93, con coma. Se quitaron `Sub`, `End Sub`, el `Dim` y dos escrituras. El material trae una pregunta sobre la columna en que queda el 4 (sección 2). Transición: ya sabemos dónde vive. Ahora, qué dice.

# Del algoritmo al código {seccion=cap3}

> Tres intereses: 20 000, 50 000 y 16 000. La macro corre sin un solo mensaje y deja un total de 36 000. Deberían ser 86 000. Las tres cuentas están bien.

???
Lo que está mal es una letra. La pregunta de la sección: qué hace VBA cuando se le nombra una variable que no existe. Depende de una línea que va antes de todo lo demás. El analista y los créditos son inventados; las cifras salen de la rutina, ejecutada en Excel.

## De `Inicio` y `Fin` a `Sub` y `End Sub`: las cuentas son las mismas {columnas=1:1 fuente="Microsoft (2018p), párrafo inicial y Remarks"}

```pseudo El algoritmo
Inicio
    capital <- 2000000
    tasa    <- 0.015
    meses   <- 3
    interes <- capital * tasa * meses
    Escribir "Interes: ", interes
    //> Interes: 90000
Fin
```

|||

```vba El procedimiento
Option Explicit

Sub InteresSimple()
    Dim capital As Currency, tasa As Double
    Dim meses As Integer, interes As Currency
    capital = 2000000
    tasa = 0.015
    meses = 3
    interes = capital * tasa * meses
    Debug.Print "Interes:"; interes
    '> Interes: 90000
End Sub
```

???
Lo que VBA añade está antes y alrededor: `Option Explicit`, `Sub` y `End Sub`, y los `Dim`. El procedimiento lleva nombre, y con ese nombre se ejecuta; todo el código ejecutable tiene que estar dentro de un procedimiento. La asignación va con el signo igual y el comentario empieza con un apóstrofo. Un `Sub` no devuelve un valor; las funciones son el capítulo 8. Se quitaron el comentario, la variable `total` y su escritura, y los `Dim` se repartieron en dos líneas para que quepan. Transición: la macro del analista.

## La rutina de los tres intereses. Corre sin un mensaje. ¿Qué total informa, y por qué? {.pregunta tipo=E3}

```vba Sin Option Explicit
1  Dim interes As Currency, totalInteres As Currency
2  interes = 1000000 * 0.02
3  totalInteres = totalInteres + interes
4  interes = 2500000 * 0.02
5  totalIntres = totalInteres + interes
6  interes = 800000 * 0.02
7  totalInteres = totalInteres + interes
8  Debug.Print "Total de intereses:"; totalInteres
```

::: respuesta
**36 000.** La línea **5** no es un error para VBA: crea `totalIntres` y le guarda 70 000. Los 50 000 nunca llegan al total.
:::

???
Es una declaración implícita: una variable se puede declarar con solo usarla en una asignación, y queda de tipo `Variant`. `totalInteres` se queda en 20 000 y termina en 36 000. En el material el bloque lleva `Sub`, líneas en blanco y una escritura más, y la línea es la 7; aquí, numerado y sin ellas, es la 5. El E3 de la sección repite el defecto con tres abonos, en los cuatro lenguajes: Python y R también crean la variable al asignarle, sin avisar. Transición: la defensa es una línea.

## Con `Option Explicit`, un nombre mal escrito falla antes de ejecutar, no después {.idea fuente="Microsoft (2018n), Observaciones"}

Va en el módulo antes de cualquier procedimiento. Excel respondió «Compile error: Variable not defined», y la rutina no llegó a ejecutarse.

???
Con ella hay que declarar explícitamente todas las variables. En el código quedó seleccionado `totalIntres =`, el nombre que nadie declaró. No hace falta compilar a mano: al llamar la rutina salió el mismo aviso antes de ejecutar ninguna línea. El editor tiene una opción para incluirla en los módulos nuevos; la documentación no dice dónde está y en el Excel del capítulo no se buscó: se escribe a mano. Transición: y declarar, ¿qué hace exactamente?

## Una variable numérica declarada nace en 0, y el `As` vale solo para el nombre que lo lleva {columnas=3:2 fuente="Microsoft (2019g), Observaciones; Microsoft (2018t), introducción"}

```vba Lo que hace Dim {resaltar=2}
Dim cuotas As Integer, saldo As Currency, nombre As String
Dim tasaA, tasaB As Double

Debug.Print cuotas; saldo
'>  0  0
Debug.Print "[" & nombre & "]"
'> []
Debug.Print TypeName(tasaA)
'> Empty
Debug.Print TypeName(tasaB)
'> Double
```

|||

- Una cadena nace vacía.
- `tasaA` no es `Double`: sin tipo, queda `Variant`, que nace en `Empty`.
- Por eso el curso repite `As` en cada nombre.

???
Es lo que los capítulos 2, 4 y 5 dijeron de paso. `TypeName` responde con el nombre del tipo del dato que recibe; el capítulo la usa para preguntarle a Excel qué tiene guardado. Microsoft lo dice con su propio ejemplo: en `Dim intX, intY, intZ As Integer` solo `intZ` es entera. Cada ejecución empieza de cero: las rutinas del curso no usan `Static`. Se quitaron `Option Explicit`, `Sub` y `End Sub`. Transición: una estructura que el capítulo 4 dejó anunciada.

## `ClasificarMoraB` corre con `dias = 120`. ¿Qué escribe en la ventana Inmediato? {.pregunta tipo=E2 columnas=1:1}

```vba Dos casos que se solapan
dias = 120
Select Case dias
    Case Is > 30
        gestion = "Cobro administrativo"
    Case Is > 90
        gestion = "Cobro juridico"
    Case Else
        gestion = "Recordatorio"
End Select
Debug.Print gestion
```

|||

- **a.** Cobro juridico: es el caso más exigente que cumple.
- **b.** Cobro juridico: se ejecutan los dos y queda el último.
- **c.** Cobro administrativo.
- **d.** Recordatorio: con dos casos a la vez pasa a `Case Else`.

::: respuesta
**c.** `Select Case` ejecuta solo el primer caso que coincide. El de los 90 días no se alcanza nunca, con ningún dato.
:::

???
Es el E2 de la sección; así salió al ejecutarla. Es la cascada del capítulo 4: decide la primera condición que se cumple. El arreglo es escribir primero el caso más exigente, o usar tramos con `To` que no se solapen. Un caso admite un valor, un intervalo con `To` o una comparación con `Is`, separados por comas. Sin `Case Else`, un valor que no coincide sigue de largo sin aviso. Los tramos y las gestiones son inventados. Se quitaron `Option Explicit`, `Sub`, `End Sub`, el `Dim` y las líneas en blanco; las opciones se acortaron. Transición: el `Dim` fija un tipo. ¿Qué se elige al elegirlo?

# Tipos de datos y Currency {seccion=cap4}

> Un analista declara la tasa `As Currency`. Para 10 000 000 al 1,256 % mensual, la macro informa 126 000 de interés. A mano son 125 600. Ninguna multiplicación está mal hecha.

???
Recordaba del capítulo 1 que el dinero no se guarda en punto flotante y sacó su propia regla: todo lo que tenga decimales va `As Currency`. La pregunta de la sección: en qué tipo guardaría usted esa tasa. El caso es inventado; las cifras salen de la rutina, ejecutada en Excel.

## Elegir el tipo es elegir también lo que la variable no va a poder guardar {fuente="rangos: Microsoft (2018b), Set intrinsic data types"}

| Tipo | Rango | En este curso |
|---|---|---|
| `Integer` | De −32 768 a 32 767 | Cuentas pequeñas: meses, cuotas |
| `Long` | De −2 147 483 648 a 2 147 483 647 | Cuentas que pueden crecer: filas, créditos |
| `Double` | Punto flotante de doble precisión | Tasas, factores, resultados intermedios |
| `Currency` | Entero con escala: cuatro decimales fijos | Importes: saldo, cuota, abono, interés |
| `String` | Texto de longitud variable | Nombres, códigos, mensajes |
| `Boolean` | `True` o `False` | Respuestas de sí o no |
| `Variant` | Cualquier valor | El que queda cuando no se elige. Se evita |

???
La última columna es criterio del docente. En Python y en R nadie declara nada: el tipo llega con el valor, y un saldo queda con el mismo tipo que una tasa. En VBA lo fija el `Dim`, antes de que haya valor; el material lo muestra en los cuatro lenguajes (sección 4). Un `Variant` con un número ocupa 16 bytes donde un `Integer` ocupa 2, y puede cambiar de tipo de una asignación a otra: con él, el `Dim` deja de decir qué guarda cada variable. Transición: por qué el dinero va en `Currency`.

## `Currency` suma cien centavos y da un peso; `Double`, no {fuente="Microsoft (2018e), párrafo inicial"}

```vba Cien movimientos de un centavo, sumados de dos maneras
Dim sumaDoble As Double, sumaMoneda As Currency, i As Integer

For i = 1 To 100
    sumaDoble = sumaDoble + 0.01
    sumaMoneda = sumaMoneda + 0.01
Next i

Debug.Print (sumaDoble = 1)
'> False
Debug.Print (sumaMoneda = 1)
'> True
```

Un `Currency` es un entero de 64 bits con escala de 10 000: quince dígitos antes del separador decimal y cuatro después.

???
Es la suma del capítulo 1, que allí no dio un peso. En VBA el arreglo fue cambiar una palabra del `Dim`; en Python se resuelve con `Decimal` y en R contando centavos enteros. La justificación de por qué un importe no va en punto flotante está en la sección 4 del capítulo 1 y no se repite. Una salvedad: en el capítulo 5 la cuota se declaró `As Double` para comparar la tabla con Python y R; la regla del curso es la otra. Se quitaron `Sub`, `End Sub` y el comentario. Transición: cuatro decimales. ¿Alcanzan siempre?

## `tasa As Currency`, y luego `tasa = 0.01256`. ¿Qué escribe `Debug.Print tasa`? {.pregunta tipo=E2}

- **a.** 0.01256: un `Currency` guarda los decimales que reciba.
- **b.** 0.0125: corta lo que pase del cuarto decimal.
- **c.** 0.0126: guarda cuatro decimales, y redondeó.
- **d.** Nada: la asignación se detiene con el error 6.

::: respuesta
**c.** El quinto decimal no cabe. Desde ahí todas las cuentas se hacen con el 1,26 %, con toda exactitud y sin ningún aviso.
:::

???
Es una pregunta del cuestionario del capítulo, sobre la rutina `TasaEnCurrency`. La variable `Double` conservó la tasa completa: 0.01256. El Excel del capítulo escribió los decimales con coma. Transición: en pesos.

## Es lo que se liquida de más cada mes por cada 10 millones: 126 000 y no 125 600 {.dato cifra="$400"}

No es un centavo que se pierde al sumar: es otra tasa, la del 1,26 %, que no es la del contrato. Y se repite en cada crédito que use esa variable.

???
Es el E7 de la sección. No es error de punto flotante ni dos redondeos válidos del mismo interés. Y la cifra correcta no es 126 000 «porque el dinero va en Currency»: la tasa no es dinero. Transición: el otro extremo de la tabla, el tipo más corto.

## El destino es amplio, pero el producto de dos `Integer` se desborda antes de llegar {columnas=1:1 fuente="Microsoft (2017), tercera causa"}

```vba 1 200 créditos, 30 días de mora cada uno {resaltar=5}
Dim creditos As Integer, dias As Integer
Dim total As Long
creditos = 1200
dias = 30
total = creditos * dias
Debug.Print total
```

|||

- Excel respondió: «Run-time error '6': Overflow».
- Los 36 000 caben de sobra en un `Long`. Lo que no cabe es el producto.
- El remedio: `total = CLng(creditos) * dias`, que escribió 36000.

???
Un `Integer` llega a 32 767. El aviso trae cuatro botones: Help, Continue (apagado), End y Debug; con Debug el editor queda en pausa, con la línea del producto en amarillo. El otro remedio es no llegar ahí: una cantidad que puede crecer se declara `Long` desde el principio. El capítulo 5 llegó a este error con un contador que pasaba de 32 767. Se quitaron `Sub` y `End Sub`, y el `Dim` se repartió en dos líneas. Transición: y cuando el valor no es del tipo de la variable.

## Un tipo decide qué pasa con un valor que no es de los suyos, y no avisa

```vba Convertir de un tipo a otro
plazo = 2.5                 ' plazo es Integer
Debug.Print plazo
'>  2
plazo = 3.5
Debug.Print plazo
'>  4
texto = "1850000"           ' lo que devolveria un InputBox
Debug.Print texto & 500
'> 1850000500
Debug.Print CCur(texto) + 500
'>  1850500
```

Y `CInt(True)` respondió −1: contar valores lógicos sumándolos restaría.

???
Con 2,5 y con 3,5, que están a la misma distancia de dos enteros, Excel dejó el entero par; con 5,9 dejó 6. Afina lo que dijo el capítulo 2, que VBA redondea al entero más cercano. Lo del ,5 no lo dice la página citada: es lo que se ejecutó. `InputBox` devuelve una cadena; por eso los capítulos anteriores la envolvían en `CCur`. El E3 de la sección es un CDT a 2,4 años con el plazo declarado `As Integer`: liquida dos años, 920 000 en vez de 1 104 000, y la línea que lo decide es el `Dim`. Se quitaron `Sub`, `Dim`, el caso de 5,9 y las líneas de `TypeName`; el primer comentario se cambió. Transición: la regla.

## Los importes en `Currency`; las tasas y los factores en `Double` {.idea}

Y lo que se cuenta, en `Integer` o en `Long`, mirando hasta dónde puede crecer. Cada nombre, con su `As`.

???
Es criterio del docente, y la regla que siguen las rutinas del curso. Es el E8 de la sección: una buena respuesta no reparte los tipos de memoria, dice qué se perdería con el otro. Lo que nadie dice: los tipos se cruzan en cada producto de un saldo por una tasa; el resultado se guarda en `Currency` y ahí se redondea a cuatro decimales. Conviene que sea una decisión de quien escribe. Si la sesión se parte en dos, el corte natural está aquí. Transición: hasta ahora los datos estaban escritos dentro de la rutina.

# La hoja: Range y Cells {seccion=cap5}

> La misma tarea y los mismos 100 000 valores. Escrita de una manera tardó 3,9 segundos; de otra, 0,05. ¿Dónde se fue el tiempo?

???
Una macro que deja 100 000 valores en una columna. La analista revisa las cuentas y no hay nada que acelerar. Es inventada; los tiempos se midieron en el Excel del capítulo.

## `Cells(5, 3)` es la celda C5: primero la fila, después la columna {columnas=3:2 fuente="Microsoft (2019h), Ejemplo; Microsoft (2019c), Parameters"}

```vba Dos maneras de nombrar una celda
Debug.Print Range("B2").Address
'> $B$2
Debug.Print Cells(5, 3).Address          ' fila 5, columna 3
'> $C$5
Debug.Print Cells(3, 5).Address          ' fila 3, columna 5
'> $E$3
Debug.Print Range("B2:B4").Address; Range("B2:B4").Count
'> $B$2:$B$4 3
```

|||

- `Range` lleva la dirección como texto.
- `Cells` lleva dos números, y un número puede ser una variable que cambia en cada vuelta.
- Con los números al revés, Excel señala otra celda y no avisa.

???
Excel llega a una celda bajando por cuatro niveles: `Application`, `Workbook`, `Worksheet` y `Range`; una celda sola también es un `Range`. El mapa interactivo del material muestra lo que respondió Excel en cada nivel (sección 5). «C5» nombra primero la columna; `Cells(5, 3)`, primero la fila. Se quitaron `Sub`, `End Sub` y una escritura. Transición: señalar una celda no es leerla.

## `.Value` lee a la derecha del signo igual y escribe a la izquierda {fuente="Microsoft (2019d), párrafo inicial; Microsoft (2019j), Ejemplo"}

```vba El interés, con los datos en la hoja {resaltar=1-3,6}
capital = Range("B2").Value
tasa = Range("B3").Value
meses = Range("B4").Value

interes = capital * tasa * meses
Range("B5").Value = interes

Debug.Print TypeName(Range("B2").Value); " "; TypeName(capital)
'> Double Currency
```

Sin decir de qué hoja, `Range` y `Cells` trabajan sobre la **hoja activa**: la que esté al frente.

???
Lo conocen desde el capítulo 2, donde `capital = Range("B2").Value` apareció sin explicación. El 2 000 000 de la celda llegó como `Double`, y al guardarlo en `capital` se convirtió al tipo que el `Dim` había fijado: es la sección 4 aplicada a la hoja. Una celda donde nadie escribió devuelve `Empty`. La misma rutina, sin cambiarle una letra, trabaja sobre una hoja o sobre otra según cuál esté al frente; para que no dependa de eso se antepone `Worksheets("Sheet1")`. En macros ajenas puede aparecer `Range("B2") = 5`, sin `.Value`: es válido; el curso lo escribe siempre. Se quitaron `Sub`, los `Dim`, las tres líneas que ponen los datos en la hoja y dos escrituras. Transición: el orden de `Cells`, a prueba.

## Las dos escriben 500 000 en tres celdas. Solo cambia el orden en `Cells`. ¿Dejan lo mismo? {.pregunta tipo=E4 columnas=1:1}

```vba Versión A
Dim k As Long
For k = 2 To 4
    Cells(k, 10).Value = 500000
Next k
```

|||

```vba Versión B
Dim k As Long
For k = 2 To 4
    Cells(10, k).Value = 500000
Next k
```

::: respuesta
No. La **A** escribe en la columna J, de J2 a J4. La **B** escribe en la fila 10, de B10 a D10. Excel no avisó en ninguno de los dos casos.
:::

???
Es el comparador E4 de la sección; así quedó la hoja al ejecutarlas. En la A lo que cambia es la fila y la columna es siempre la 10, la J. `k` es `Long` por la razón de la sección 4: una fila es una cuenta que puede crecer. El material usa `Cells` así para dejar en la columna D el saldo de cada mes de `OtroAcuerdo`. Se quitaron `Sub` y `End Sub`. Transición: lo que cuesta cada `.Value`.

## Leer 100 000 celdas de una sola vez tardó unas nueve veces menos que leerlas de una en una {fuente="tiempos medidos en Excel 16.115 para Mac el 23 de noviembre de 2026: mediana de tres repeticiones; Microsoft (2025b)"}

![Leer n celdas de una columna, de una en una y de una sola vez; los dos ejes son logarítmicos](recursos/cap06/chart-rendimiento-hoja.json){alto=430}

???
Cada `.Value` es un viaje entre el código y la hoja. Microsoft recomienda reducirlos: obtener o establecer los valores de todo un rango en una sola línea, con un `Variant` que contenga una matriz bidimensional. Leer 100 000 celdas: 0,0864 segundos frente a 0,0096. En el eje vertical cada marca vale diez veces la anterior. La gráfica es la del interactivo como abre, en «Leer de la hoja»; el botón «Escribir en la hoja» muestra la otra (sección 5). Son tiempos de un equipo y de un día, con la actualización de pantalla encendida. Los arreglos son el capítulo 7. Transición: y al escribir, la diferencia es otra.

## Escribir 100 000 valores en un bloque tardó unas 74 veces menos: 0,053 s frente a 3,90 {.dato cifra="74 veces"}

Las cuentas eran las mismas. Ante una macro lenta que llena un reporte, busque primero un `.Value` dentro de un ciclo.

???
Es el E7 de la sección. El tiempo estaba en los viajes a la hoja y no en las cuentas: 100 000 viajes o uno. En el tiempo de la versión en bloque está incluido llenar el arreglo. Con mil valores la diferencia ya estaba: 0,039 frente a 0,0006. La recomendación de qué buscar primero es criterio del docente. Transición: ya sabemos dónde vive la rutina, qué declara y cómo llega a la hoja. Falta seguirla.

# Depurar con F8 {seccion=cap6}

> Es la rutina de la apertura. ¿En qué instrucción el saldo se volvió negativo, y por qué el ciclo no lo evitó?

???
En el capítulo 5 respondieron preguntas así con una tabla hecha a mano: una fila por cada evaluación de la condición. Funciona, pero un descuido en la tercera fila daña las siguientes. El editor puede mostrar, parada por parada, lo que iría en cada fila.

## `Step Into` ejecuta una instrucción cada vez y deja las variables a la vista {fuente="Microsoft (2018w), párrafo inicial; Microsoft (2018i), párrafo inicial y Elementos de la ventana"}

- Con el cursor dentro de la rutina: `Debug › Step Into`. Se detiene **antes** de la primera línea de código.
- La línea en amarillo es la que está *por* ejecutarse, no la que acaba de ejecutarse.
- La ventana **Locales** muestra cada variable del procedimiento: nombre, valor y tipo.
- Mientras la rutina está en pausa, el título del editor termina en `[break]`.

???
La documentación le asigna la tecla F8, y por ella se llama la sección; no da atajo para Mac. En el Excel para Mac del capítulo el menú muestra ⇧⌘I, y con él se hizo todo el recorrido. Si F8 no responde, usar el menú. De la pausa se sale dejándola continuar con Run o abandonándola con Reset. Queda pendiente, y el material lo dice: cómo se detiene en Excel para Mac una rutina que no termina. Hacerlo en vivo con `OtroAcuerdo`. Transición: la pregunta de la sección.

## Recorra `OtroAcuerdo` paso a paso. ¿En qué instrucción el saldo se volvió negativo? {.pregunta tipo=E1}

```vba 1 850 000 en abonos de 500 000 {resaltar=5}
saldo = 1850000
abono = 500000
meses = 0
Do While saldo > 0
    saldo = saldo - abono
    meses = meses + 1
Loop
Debug.Print meses, saldo
```

::: respuesta
En la **cuarta** ejecución de `saldo = saldo - abono`: entró con 350 000 y salió con −150 000. La condición se pregunta antes de la resta, no después.
:::

???
Es la respuesta a la pregunta de hoy, y la encuentran ellos, en Excel o con el simulador «OtroAcuerdo, paso a paso» del material: 23 paradas (sección 6). Con 350 000 la condición era verdadera, y la vuelta se hizo completa. Se quitaron `Sub`, `Dim` y `End Sub`. Transición: lo que mostraba Locales.

## El cuarto abono cobró 150 000 de más, y la rutina hizo lo que dice su código

| La resta, por ejecutarse | saldo | meses | Sale con |
|---|---|---|---|
| 1.ª vez | 1 850 000 | 0 | 1 350 000 |
| 2.ª vez | 1 350 000 | 1 | 850 000 |
| 3.ª vez | 850 000 | 2 | 350 000 |
| 4.ª vez | 350 000 | 3 | **−150 000** |

> Cuatro abonos de 500 000 son 2 000 000, y la deuda era de 1 850 000.

???
La tabla es de esta presentación: son las cuatro paradas en la resta del recorrido del material, las mismas filas de la tabla de evaluaciones del capítulo 5. ¿Están bien las cifras, entonces? Cuatro meses, sí; el saldo negativo dice que se cobró de más. El arreglo es el del capítulo 5: una selectiva que ajuste el último abono. Transición: lo que el editor hace distinto de la traza a mano.

## Tres cosas que la traza a mano hacía distinto {fuente="Microsoft (2018j), tabla de comandos"}

::: tarjetas {.paso}
### No se detuvo en el `Dim`
Una declaración no es código ejecutable. Sí se detuvo en `Sub` y en `End Sub`.
### Las variables ya valían 0
En la primera parada, antes de ejecutar nada. La raya de «sin valor» no existe para un número declarado.
### Más paradas que filas
Una por cada línea ejecutable, incluido el `Loop`: **23** paradas para cuatro vueltas.
:::

???
De la línea `Sub` pasó a la primera asignación. Es coherente con lo que dice Microsoft de los puntos de interrupción: no se pueden poner en comentarios, declaraciones ni líneas en blanco. En Locales, la primera línea es una entrada con el nombre del módulo; debajo, las tres variables con el tipo que les dio el `Dim`. Transición: a predecir.

## Con `Step Into`, ¿cuánto vale `k` cuando la línea `Debug.Print` está resaltada? {.pregunta tipo=E1 columnas=3:2}

```vba Tres abonos crecientes
Sub AbonosCrecientes()
    Dim saldo As Currency, abono As Currency, k As Integer
    saldo = 900000
    For k = 1 To 3
        abono = 100000 * k
        saldo = saldo - abono
    Next k
    Debug.Print k; saldo
End Sub
```

|||

- **a.** 0
- **b.** 3
- **c.** 4
- **d.** No se puede saber.

::: respuesta
**c.** Locales muestra `saldo` 300000, `abono` 300000 y `k` 4: VBA suma el paso al terminar la vuelta y repite la prueba.
:::

???
Es la tabla de traza de la sección 6, vuelta pregunta; las opciones son de esta presentación. Las otras paradas: en `Sub`, las tres variables valen 0; en el `For`, saldo 900000; en cada `Next k`, 800000, 600000 y 300000, con `k` en 1, 2 y 3. El capítulo 5 dijo dónde suma VBA el paso. Transición: veintitrés pulsaciones se soportan; 240 cuotas, no.

## Un punto de interrupción detiene la rutina solo donde interesa {fuente="Microsoft (2018v), párrafo inicial, To set a breakpoint y Note"}

- Se pone con `Debug › Toggle Breakpoint`, o con un clic en el margen, junto a la línea.
- `Run` deja correr la rutina hasta esa línea, que queda en amarillo y **sin ejecutar**.
- Cada nueva pulsación de `Run` la deja correr una vuelta completa.
- **No se guarda** con el libro.

???
En Excel, la línea quedó con fondo rojo oscuro y un punto en el margen. Ejercicio del material: un acuerdo de 2 350 000 en abonos de 400 000 con el punto en la resta; se detiene seis veces, con el saldo en 2350000, 1950000, 1550000, 1150000, 750000 y 350000, y al final Inmediato muestra 6 y −50000 (sección 6). En una decisión, el paso a paso muestra por dónde pasó: el material recorre así el `Select Case` de la mora. El capítulo no usó Step Over ni Run To Cursor. Transición: lo que el editor no hace.

## El editor muestra lo que pasó. Decidir si eso debía pasar le toca a quien lee {.idea}

Ningún aviso lo va a hacer por usted.

???
Es el cierre del recorrido de `OtroAcuerdo` en el material. A juicio del docente, con una rutina ajena suele decir más saber qué líneas no se ejecutaron que leer el código entero. Transición: el paso a paso sirve cuando la rutina corre y el resultado no convence. ¿Y cuando se detiene sola?

# Errores y seguridad {seccion=cap7}

> El analista probó la macro con doce, veinticuatro y treinta y seis meses. La gerente la ejecuta con el plazo en cero. Ve un aviso en inglés, un número de error y un botón que le abre el código.

???
Una macro que calcula la cuota de un crédito sin intereses: el capital dividido entre el plazo. La pregunta de la sección: qué vio esa persona, y qué debió ver. El caso es inventado; el aviso es el que mostró Excel.

## Tres momentos en que algo sale mal, y en el tercero Excel no avisa

| Cuándo avisa | Qué pasa | Dónde se vio hoy |
|---|---|---|
| **Antes de ejecutar**: error de compilación | «Compile error». La rutina no arranca | El nombre mal escrito, con `Option Explicit` |
| **Durante la ejecución**: error de ejecución | «Run-time error». Se detiene en una instrucción | El error 6 del producto de dos enteros |
| **Nunca**: error de lógica | Termina sin avisos y el resultado está mal | La tasa de cinco decimales; el saldo negativo |

???
El tercero se encuentra probando y siguiendo la rutina paso a paso. Lo que sigue trata el segundo. Transición: la rutina del analista.

## Un error no previsto detiene la rutina, y su número no siempre nombra la causa {columnas=1:1 fuente="Microsoft (2018m), Observaciones"}

```vba El plazo, en cero {resaltar=5}
Dim capital As Currency
Dim plazo As Integer, cuota As Currency
capital = 12000000
plazo = 0
cuota = capital / plazo
Debug.Print "Cuota:"; cuota
```

|||

- Excel respondió: «Run-time error '6': Overflow».
- No el 11, «Division by zero».
- La misma división, escrita con `?` o guardada en un `Double`, dio el 11. Guardada en un `Currency`, el 6.

???
Sin una instrucción `On Error`, cualquier error en tiempo de ejecución es grave: se muestra el mensaje y la ejecución se detiene. El aviso trae los botones Help, Continue (apagado), End y Debug; Debug deja el editor en pausa con la línea en amarillo, y eso fue lo que vio la gerente. El capítulo 4 ya había anotado otro caso en que dividir entre cero informa el 6: cero entre cero. Se quitaron `Sub` y `End Sub`, y el `Dim` se repartió en dos líneas. Transición: dos maneras de que ese aviso no aparezca.

## Plazo en cero, y ninguna muestra el aviso de Excel. ¿Qué escribe cada una? {.pregunta tipo=E4 columnas=1:1}

```vba Versión A
capital = 12000000
plazo = 0
If plazo <= 0 Then
    Debug.Print "El plazo debe ser mayor que cero."
    Exit Sub
End If
cuota = capital / plazo
Debug.Print "Cuota:"; cuota
```

|||

```vba Versión B
On Error Resume Next
capital = 12000000
plazo = 0
cuota = capital / plazo
Debug.Print "Cuota:"; cuota
```

::: respuesta
La **A** escribe que el plazo debe ser mayor que cero. La **B** escribe «Cuota: 0», como si la cuenta se hubiera hecho. Solo la A dice la verdad.
:::

???
Es el comparador E4 de la sección; así salió al ejecutarlas. La A es la guardia de los capítulos 4 y 5: preguntar por el dato antes de usarlo; `Exit Sub` termina el procedimiento ahí. En la B la división falla, `On Error Resume Next` pasa a la instrucción siguiente y esa escribe `cuota`, que sigue en el 0 con que nació. A juicio del docente, en una rutina de cálculo esa forma convierte un error que avisa en uno de lógica, que no avisa; conviene reconocerla en macros ajenas. El error queda en `Err.Number`, pero solo lo ve quien lo consulta. Se quitaron `Sub`, `Dim` y `End Sub`. Transición: y para lo que no se puede prever con un `If`.

## `On Error GoTo` lleva la ejecución a la parte escrita para cuando algo falla {fuente="Microsoft (2018m), Sintaxis y Observaciones; Microsoft (2018a), párrafo inicial"}

```vba Atrapar el error {resaltar=1,6,8}
    On Error GoTo Fallo
    capital = 12000000
    plazo = 0
    cuota = capital / plazo
    Debug.Print "Cuota:"; cuota
    Exit Sub

Fallo:
    Debug.Print "Error"; Err.Number; "- "; Err.Description
    '> Error 6 - Overflow
```

El `Exit Sub` de antes de la etiqueta evita que el controlador se ejecute cuando no hubo ningún error.

???
`Fallo:`, con sus dos puntos, es la etiqueta a la que salta la ejecución. Lo que pasó queda en el objeto `Err`; aquí se usan `Number` y `Description`, que salió en inglés. El mismo esquema responde lo que el capítulo 5 dejó abierto al validar un monto: con `CCur("dos millones")`, el controlador escribe «Error 13 - Type mismatch». A juicio del docente, la guardia se prefiere siempre que el error se pueda prever, y en un libro que va a usar otra persona el mensaje se redacta para ella. Se quitaron `Sub`, `Dim` y `End Sub`. Transición: todo esto supone que la macro la escribió alguien de buena fe.

## Una macro es un programa: tres hábitos antes de habilitarla {fuente="Microsoft (2026c), párrafo inicial y Versiones de Office afectadas por este cambio"}

::: tarjetas {.paso}
### Si no la esperaba, no la habilite
Aunque el remitente sea conocido.
### Si la esperaba, averigüe qué hace
Y con el código a la vista, léalo: hoy tiene con qué empezar a seguirlo.
### Fíjese en la extensión
Un «simple reporte» que llega como `.xlsm` merece una pregunta.
:::

???
Los tres hábitos son criterio del docente. Según Microsoft, las macros de VBA son una vía común para desplegar malware y ransomware, y por eso Office está pasando a bloquear las de archivos que vienen de Internet; ese bloqueo solo afecta a equipos con Windows. En un Mac queda el aviso al abrir; en el capítulo no se llegó a ver. La extensión solo dice que el libro puede traer macros, no qué hacen. Es una pregunta del cuestionario. Transición: el cierre.

# Cierre y práctica {seccion=eval}

## Lo que se llevan hoy {.cierre}

- Las cifras de la analista: **4 meses, sí**; el saldo de −150 000 dice que el cuarto abono cobró 150 000 de más. La rutina hizo lo que dice su código.
- El código vive en un módulo del libro, y se sigue con `Step Into` y la ventana Locales.
- `Option Explicit` antes de todo, y cada variable con su `As`.
- Importes en `Currency`; tasas en `Double`.
- Un `.Value` dentro de un ciclo es un viaje a la hoja por vuelta.

???
Volver a la pregunta del principio y a lo que respondieron a simple vista. Para contestarla hubo que encontrar la rutina, ejecutarla y seguirla; nadie escribió una macro. Una macro ajena no viene con su autor: viene con su código, y con lo que usted pueda leer en él.

## Para practicar: Excel abierto, y la evaluación del capítulo

- Repita en el editor el recorrido de `OtroAcuerdo`, o úselo en el **simulador** de la sección 6.
- Las **trazas** de Locales de la sección 6: seis paradas, seis detenciones y el `Select Case`.
- **De la aplicación a la celda** y **Celda por celda o en bloque**, en la sección 5.
- **Cuestionario integrador** de diez preguntas, con puntuación automática.
- En Moodle: el juego de este contenido.

???
Los dieciséis ejercicios del material piden interpretar: anticipar lo que mostrará el editor, encontrar la línea que decide un error, comparar dos rutinas. El syllabus remite a la charla tutorial «Entorno de programación VBA»; anuncia un video sin dar su dirección. Lo que viene: el capítulo 7, los arreglos, que la sección 5 solo asomó: guardar muchos valores en una sola variable.
