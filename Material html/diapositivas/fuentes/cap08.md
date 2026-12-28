---
modulo: ../../08_LPF_Funciones.html
agenda: si
duracion: 90
---

<!--
  Capítulo 8 · Funciones. Es el último del curso.
  El capítulo tiene 10 horas en el syllabus; se suponen 90 minutos de exposición y el resto
  de práctica con el material (los tres interactivos, las trazas, el cuestionario integrador
  y la actividad H5P de Moodle). Si se reparte en dos sesiones, el corte natural está entre
  las secciones 4 y 5: cómo se escribe y se llama una función primero; dónde viven sus
  variables, la hoja y los casos financieros después.

  Se proyecta el pseudocódigo, que es lo que se evalúa. VBA va al frente donde el
  comportamiento es de VBA (el parámetro sin marca, los paréntesis) y en toda la sección 6,
  que trata la hoja de Excel.

  El arco:
  · La pregunta de la clase: dos funciones de valor presente reciben los mismos tres flujos
    y la misma tasa. Una da 100 000 y la otra 90 909,09. Ninguna falló. ¿Qué hay que leer en
    una función antes de usarla?
  · Lo que hace falta para responderla: qué es una pieza con nombre y cómo se lee un
    programa hecho de piezas (1), la que entrega y la que solo hace (2), qué le pasa al dato
    de quien llama (3), los argumentos que la llamada no da (4), las variables que la
    función usa sin recibirlas (5), la función que llama una celda (6) y las propias frente
    a las de Excel (7).
  · La respuesta, en el cierre: la de Excel supone que el primer flujo ocurre al final del
    primer periodo, y la propia, hoy. De una función se lee qué recibe, qué devuelve y qué
    toca además, y, antes de cambiarla por otra, qué supone.

  Quedan fuera, para el material: el E8 de si vale la pena partir, las tres ganancias y el
  costo de partir, `Call` y la función llamada como `Sub`, Step Over, el E8 de Sub o
  Function, la traza de las dos llamadas por valor, el E2 del abono a la segunda cuota, el
  número variable de argumentos (`ParamArray`, `*abonos`, `...`), el «ordene los pasos» del
  abono, la traza de la global y las dos locales, `Static`, la coma y el punto y coma de la
  fórmula, el E2 del flujo que cambia, `#NAME?`, la cuota y la tasa efectiva como
  funciones, el emparejamiento, el glosario y «El curso, de un vistazo».
-->

## Dos funciones y los mismos tres flujos: una da 100 000 y la otra 90 909,09. Ninguna falló {.gancho etiqueta="La pregunta de hoy"}

La tasa también es la misma. Un analista usa la función de valor presente de Excel; su jefa, una escrita en la empresa. ¿Qué hay que leer en una función antes de confiar en su número? El caso es inventado.

???
Es la apertura de la sección 7 del capítulo. Pedir una hipótesis rápida y anotarla: ¿redondeo, tasa mensual frente a anual, un flujo que se ignora? Son los distractores de la última pregunta del cuestionario. Desde el capítulo 1 usted lee funciones ajenas: `Escribir`, `Longitud`, `UBound`. Hoy se leen por dentro. Transición: primero, por qué alguien escribe una función propia.

# Partir el problema en piezas {seccion=cap1}

> Viernes, cuatro de la tarde: la cuota debe redondearse al peso hacia arriba. La fórmula está en cuatro programas. La analista corrige tres. El lunes, el simulador ofrece una cuota que el plan de pagos no reconoce.

???
El capítulo 5 escribió la línea de la cuota fija, idéntica, en el plan de pagos, el simulador de plazos, el saldo insoluto y la TIR. Una copia que se queda atrás no produce ningún mensaje: produce dos cifras para la misma cuota. La pregunta de la sección: cómo se escribe una cuenta una sola vez.

## Una cuenta escrita una vez y con nombre: quien la necesita no la repite, la llama {fuente="Microsoft (2018h), In this article"}

```pseudo La cuota fija, partida en dos piezas {resaltar=6,10}
Funcion FactorAnualidad(tasa, n)
    Retornar (1 - (1 + tasa) ^ (-n)) / tasa
FinFuncion

Funcion CuotaFija(capital, tasa, n)
    Retornar capital / FactorAnualidad(tasa, n)
FinFuncion

Inicio
    Escribir "Cuota: ", CuotaFija(capital, tasa, n)
    //> Cuota: 916799.93
Fin
```

???
Es el crédito del capítulo 5: 10 000 000 al 1,5 % mensual, a 12 cuotas. Partir el programa no cambió la cifra: cambió dónde está escrita la cuenta. `Funcion` … `FinFuncion` y `Retornar` son la notación nueva del capítulo. Seguir la llamada en voz alta: el principal pide `CuotaFija`, que pide `FactorAnualidad`, que devuelve 10,9075; `CuotaFija` divide el capital por él y devuelve la cuota. Tres rutinas para una línea de salida. Se quitaron las tres asignaciones de los datos, `InteresDelMes`, `TotalIntereses` y la segunda escritura. Transición: el programa completo tiene cinco piezas.

## De cada pieza se preguntan tres cosas: qué recibe, qué devuelve y a quién llama {columnas=3:2}

![Cada caja es una rutina; cada flecha va de la que llama a la llamada](recursos/cap08/cap1-1.svg){alto=400}

|||

- **`CuotaFija`** recibe el capital, la tasa y el plazo; devuelve la cuota; llama a `FactorAnualidad`.
- **`TotalIntereses`** ya no repite la fórmula: llama a `CuotaFija` y a `InteresDelMes`.
- El cambio de regla del viernes toca una sola línea.

???
Es el interactivo «La cuota de un crédito, partida en piezas» de la sección 1: en el material se toca una caja y muestra sus tres respuestas. El programa principal no recibe ni devuelve nada: ahí están los datos, y escribe la cuota y los intereses, 1 001 599,15. Criterio del docente, las tres ganancias: un solo sitio para corregir, un nombre que dice qué se hace y una pieza que se prueba sola. El costo: para entender una línea hay que ir a otra rutina y volver. El E8 de la sección discute si vale la pena. Transición: ¿y por dónde se lee?

## Hay cuatro funciones escritas antes de `Inicio`. ¿Por dónde se empieza a leer? {.pregunta}

- **a.** Por la primera función, porque es la primera que se ejecuta.
- **b.** Por la función más larga, que es la que hace el trabajo.
- **c.** Por lo que va entre `Inicio` y `Fin`, siguiendo cada llamada hasta la rutina que nombra.
- **d.** Por cualquiera: el orden de lectura no cambia lo que se entiende.

::: respuesta
**c.** Las rutinas van escritas primero, pero ninguna se ejecuta hasta que alguien la llama. Cuando termina, el control vuelve a quien la llamó.
:::

???
Es la primera pregunta del cuestionario del capítulo. Leer las rutinas en el orden en que están escritas es leer piezas sueltas. Es la pregunta de la portada: cómo se lee un programa que nadie escribió de corrido. En el libro de sesenta macros, quien llega nuevo lee la que arranca y, ante cada nombre, decide si le basta lo que promete o va a ver cómo lo cumple. Transición: las cuatro piezas de la cuota entregaban un número. No todas las rutinas lo hacen.

# Sub y Function {seccion=cap2}

> Un practicante necesita el interés de mora para una carta. Hay una macro que lo calcula: escribe la cifra en una celda de otra hoja y termina. La cuenta está hecha, pero nadie se la entregó.

???
Para usarla, su programa tendría que ir a leer esa celda. La pregunta de la sección: qué diferencia hay entre una rutina que entrega un resultado y una que solo hace algo.

## Una rutina recibe o no recibe, y devuelve o no devuelve: cuatro combinaciones {fuente="Microsoft (2018i), In this article"}

| | Devuelve un valor | No devuelve nada |
|---|---|---|
| **Recibe argumentos** | `InteresDelMes(saldo, tasa)` | `EscribirRenglon(mes, saldo, tasa)` |
| **No recibe** | `TasaVigente()` | `EscribirEncabezado()` |

> En VBA, la columna dice si es `Function` o `Sub`; la fila, si lleva algo entre los paréntesis.

???
Es el contenido del syllabus: tipos según argumentos y retorno. Todas las rutinas de VBA de los capítulos 6 y 7 fueron `Sub`: leían, calculaban y escribían. El pseudocódigo usa `Funcion` y `Procedimiento`; Python y R escriben las cuatro igual, con `def` y `function`, y lo que cambia es si la última línea entrega algo. Criterio del docente: la casilla de arriba a la izquierda es la más fácil de probar y de reutilizar, y se prefiere siempre que la tarea sea una cuenta. Transición: en código.

## La función va dentro de una expresión; la llamada a un procedimiento ocupa la instrucción {fuente="Microsoft (2019d), Use parentheses when calling function procedures"}

```pseudo Una que entrega y una que hace {resaltar=6,10-11}
Funcion InteresDelMes(saldo, tasa)
    Retornar saldo * tasa
FinFuncion

Procedimiento EscribirRenglon(mes, saldo, tasa)
    Escribir "Mes ", mes, ": se cobran ", InteresDelMes(saldo, tasa)
FinProcedimiento

Inicio
    tasa <- TasaVigente()
    Llamar EscribirRenglon(1, 10000000, tasa)
    //> Mes 1: se cobran 150000
Fin
```

???
`Procedimiento` y `Llamar` son del pseudocódigo del curso. En VBA la llamada a un `Sub` es su nombre y los argumentos, sin paréntesis: `EscribirRenglon 1, 10000000, tasa`. `Call` no es obligatoria; el curso no la escribe. Se quitaron `TasaVigente`, `EscribirEncabezado` y el segundo renglón. El E8 de la sección pide decidir, para cinco tareas, si son `Sub` o `Function`; la pregunta que decide es si quien llama necesita un valor para seguir. Con rutinas que llaman a otras hace falta el Step Over del depurador, que el capítulo 6 dejó anunciado (sección 2). Transición: a comprobarlo.

## Dos abonos de 800 000 sobre un saldo de 5 000 000. ¿Qué escribe? {.pregunta tipo=E2 columnas=1:1}

```pseudo Un saldo y dos abonos
Funcion Abonar(saldo, abono)
    Retornar saldo - abono
FinFuncion

Inicio
    saldo <- 5000000
    nuevo <- Abonar(saldo, 800000)
    nuevo <- Abonar(nuevo, 800000)
    Escribir saldo, " ", nuevo
Fin
```

|||

- **a.** 3400000 3400000
- **b.** 5000000 4200000
- **c.** 5000000 3400000
- **d.** 4200000 3400000

::: respuesta
**c.** La función resta dentro de sí y entrega el resultado. `saldo` no recibe ninguna asignación nueva: que el parámetro se llame igual no las hace la misma variable.
:::

???
Es el E2 de la sección. La escritura se abrevió: en el material es `Escribir "saldo ", saldo, ", nuevo ", nuevo`, y las opciones llevan esos rótulos. La segunda llamada recibe `nuevo`, que ya vale 4 200 000. La variable de quien llama solo cambia si recibe una asignación. Deja sembrada la sección 3: ¿y si la función le asignara a su parámetro? Transición: cómo dice cada lenguaje qué valor entrega.

## Cada lenguaje dice a su manera qué valor entrega la función {fuente="Microsoft (2018h), In this article; Python Software Foundation (2026), 4.8. Definir funciones; R Core Team (2026a), 10 Writing your own functions"}

| Lenguaje | Cómo devuelve | En `InteresDelMes` |
|---|---|---|
| Pseudocódigo | Con `Retornar` | `Retornar saldo * tasa` |
| VBA | Asignándole a su propio nombre | `InteresDelMes = saldo * tasa` |
| Python | Con `return` | `return saldo * tasa` |
| R | El valor de su última expresión | `saldo * tasa` |

???
Por eso las funciones de R del capítulo terminan con una línea que solo tiene un valor. En Python, un `return` sin expresión, o llegar al final de la función, retorna `None`. Transición: la regla de VBA tiene una consecuencia.

## Es lo que devuelve una función numérica de VBA que olvidó asignar su nombre. No falla {.dato cifra="0" fuente="Microsoft (2018b), Remarks"}

Quien la llamó sigue calculando con ese cero.

???
El material lo llama «el cero que nadie pidió», y es una pregunta del cuestionario. Conviene tenerlo presente al leer macros ajenas: no hay mensaje de error ni se detiene nada. Transición: hasta aquí la función leyó lo que recibió. ¿Y si lo cambia?

# Cómo se pasan los argumentos {seccion=cap3}

> Una macro de cobranza muestra cuánto debería un cliente con el recargo de mora. Es una consulta. Tres semanas después, auditoría encuentra saldos inflados un 5 %. En toda la macro no hay una línea que diga «cambie el saldo del cliente».

???
Dos palabras: el parámetro es el nombre que la rutina escribe en su declaración, `saldo`; el argumento es lo que quien llama pone en ese lugar, `deuda`. La pregunta de la sección: qué relación hay entre los dos mientras la rutina se ejecuta.

## Por valor se copia; con `Ref` se comparte: la misma cuenta deja `deuda` igual o la cambia {columnas=1:1 fuente="Microsoft (2018d), In this article"}

```pseudo Por valor {resaltar=1}
Funcion ConMora(saldo)
    saldo <- saldo * 1.05
    Retornar saldo
FinFuncion

deuda <- 1000000
nuevo <- ConMora(deuda)
Escribir deuda, " ", nuevo
//> 1000000 1050000
```

|||

```pseudo Con Ref {resaltar=1}
Funcion ConMoraRef(Ref saldo)
    saldo <- saldo * 1.05
    Retornar saldo
FinFuncion

deuda <- 1000000
nuevo <- ConMoraRef(deuda)
Escribir deuda, " ", nuevo
//> 1050000 1050000
```

???
Pasar por valor copia la variable original, y lo que la rutina le haga al parámetro no se refleja en ella. Por referencia, el parámetro es otro nombre para la variable de quien llama. La única diferencia entre las dos columnas es la palabra `Ref`, y está en la declaración, no en la llamada. El visualizador «Qué se copia y qué se comparte en una llamada» lo muestra momento por momento (sección 3). Se quitaron `Inicio` y `Fin`, y las escrituras se abreviaron: en el material llevan su rótulo. Transición: en VBA la marca son dos palabras, `ByVal` y `ByRef`. ¿Y si no se escribe ninguna?

## En una macro ajena, el parámetro no lleva `ByVal` ni `ByRef`. ¿Cuánto queda en `deuda`? {.pregunta tipo=E2}

La declaración es `Function ConMora(saldo As Currency)` y dentro ejecuta `saldo = saldo * 1.05`. Con `deuda` en 1 000 000, el principal ejecuta `nuevo = ConMora(deuda)`.

- **a.** 1 050 000: sin marca, se pasa por referencia.
- **b.** 1 000 000: sin marca, se pasa por valor.
- **c.** 1 000 000: una función no puede cambiar una variable ajena.
- **d.** 0: la variable se reinicia cuando la función termina.

::: respuesta
**a.** En VBA los argumentos se pasan por referencia salvo que se diga otra cosa. Es la macro de cobranza.
:::

???
Es una pregunta del cuestionario del capítulo, y la explicación del caso de la sección. La documentación lo dice dos veces: `ByRef` es el valor por omisión. Sin marca, la función es la `ConMoraRef` de la lámina anterior, que en Excel dejó `deuda` en 1 050 000. Criterio del docente: este curso escribe siempre `ByVal` o `ByRef`, como escribe siempre los dos límites de un arreglo; un parámetro sin marca solo debería aparecer en macros ajenas. Transición: ¿y Python y R, que no tienen marca?

## Python y R no tienen marca: en Python la lista se comparte; en R el vector se copia {fuente="Python Software Foundation (2026), Notas al pie, 1; R Core Team (2026b), 4.3.3 Argument evaluation; Microsoft (2017a), In this article"}

| | Asignarle al parámetro un dato suelto | Cambiar una casilla del arreglo recibido |
|---|---|---|
| Pseudocódigo | No cambia el de quien llama, salvo con `Ref` | Lo cambia: el arreglo lleva `Ref` siempre |
| VBA | Depende de la marca; sin marca, lo cambia | Lo cambia: un arreglo entero solo pasa `ByRef` |
| Python | No lo cambia | Lo cambia: es la misma lista |
| R | No lo cambia | No lo cambia: la función trabaja sobre su copia |

> Un procedimiento que cambia un arreglo no se traduce a R línea por línea: allá la función devuelve el vector y quien llama lo asigna.

???
Es lo que el capítulo 7 dejó anunciado. En el programa de la sección, `Condonar(plan)` pone en cero la primera cuota: después de la llamada, `plan[1]` vale 0 en el pseudocódigo, en Python y en VBA, y 310 000 en R. En VBA, `ByVal cuotas() As Currency` no compila. En R se escribe `plan <- abonar(plan, 95000)`. El E2 de la sección, el abono a la segunda cuota, pregunta justo esto: 200 000 en tres pestañas y 295 000 en R. La traza E1 de las dos llamadas por valor también queda para el material. Transición: una trampa más de VBA, para quien lee macros ajenas.

## En VBA, un argumento entre sus propios paréntesis no es la variable: `ByRef` no la cambia {columnas=3:2 fuente="Microsoft (2017b), In this article"}

```vba Los paréntesis que protegen sin avisar {resaltar=6,11}
Sub Recargar(ByRef saldo As Currency)
    saldo = saldo * 1.05
End Sub

deuda = 1000000
Recargar deuda
Debug.Print "Recargar deuda: " & deuda
'> Recargar deuda: 1050000

deuda = 1000000
Recargar (deuda)
Debug.Print "Recargar (deuda): " & deuda
'> Recargar (deuda): 1000000
```

|||

- `Recargar deuda` le entrega la variable.
- `Recargar (deuda)` le entrega el resultado de una expresión, guardado en un lugar temporal.
- La diferencia es un par de paréntesis.

???
Va en VBA porque el comportamiento es solo de VBA. Es una pregunta del cuestionario. Es fácil escribir los paréntesis por costumbre, y entonces la rutina deja de hacer lo que su declaración promete. Se quitaron `Option Explicit`, la línea `Sub ProbarLosParentesis()`, el `Dim` y `End Sub`. Transición: con todo eso, a encontrar un error.

## Es una consulta: el plan suma 1 000 000. ¿Qué línea falla, y qué informa el renglón dos? {.pregunta tipo=E3}

```pseudo Una consulta que deja huella
 1 Funcion TotalConDescuento(Ref cuotas, n)
 2     cuotas[1] <- cuotas[1] * 0.5
 3     total <- 0
 4     Para i <- 1 Hasta n Hacer
 5         total <- total + cuotas[i]
 6     FinPara
 7     Retornar total
 8 FinFuncion
 9 plan <- [400000, 300000, 300000]
10 Escribir "Con descuento: ", TotalConDescuento(plan, 3)
11 Escribir "Plan original: ", plan[1] + plan[2] + plan[3]
```

::: respuesta
La **línea 2**: escribe sobre el arreglo de quien llamó. El segundo renglón informa 800 000.
:::

???
Es el E3 de la sección; la línea es la 2 también en el material. Se quitaron `Inicio`, `Fin` y la línea en blanco. El primer renglón sale bien: 200 000 + 300 000 + 300 000 = 800 000 con descuento. El error es de efecto: la función escribe sobre el dato en vez de solo leerlo. Al plan del cliente le faltan 200 000 que nadie aprobó. En R informa 1 000 000, porque la función cambió su copia: la misma rutina, traducida, parece correcta en un lenguaje y daña los datos en los otros tres. La consulta se escribe sin tocar el arreglo. Transición: la regla.

## Si el dato de quien llama puede quedar cambiado se lee en la declaración, no en la llamada {.idea}

En el pseudocódigo, `Ref`; en VBA, `ByRef` o ninguna marca; en Python, si lo que llega es una lista.

???
Es la segunda de las tres preguntas del cierre: qué toca además. Transición: la declaración dice otra cosa más: qué pasa cuando la llamada no da un dato.

# Argumentos opcionales {seccion=cap4}

> Nueve de cada diez créditos de consumo salen a 12 cuotas, y en el libro hay doscientas llamadas que terminan en «, 12». Un día alguien escribe «, 21». La función calcula sin protestar: 21 es un plazo tan válido como cualquier otro.

???
La pregunta de la sección: cómo se le da a una función un dato que casi nunca cambia, sin obligar a escribirlo en cada llamada. El caso es inventado.

## Un parámetro puede traer su propio valor para cuando la llamada no lo da {fuente="Microsoft (2018e), In this article"}

```pseudo El plazo, con 12 por omisión {resaltar=1,6}
Funcion CuotaFija(capital, tasa, n <- 12)
    Retornar capital * tasa / (1 - (1 + tasa) ^ (-n))
FinFuncion

Inicio
    Escribir "A 12 cuotas: ", CuotaFija(10000000, 0.015)
    //> A 12 cuotas: 916799.93
    Escribir "A 24 cuotas: ", CuotaFija(10000000, 0.015, 24)
    //> A 24 cuotas: 499241.02
Fin
```

???
La primera llamada no da el plazo y la función usa 12; la segunda lo da, y la cuota baja porque el mismo crédito se paga en 24 meses. El valor por omisión solo se usa cuando la llamada no dice nada. En VBA el parámetro lleva `Optional` y todos los que le siguen también tienen que ser opcionales: por eso van al final, y el curso los escribe así en los cuatro lenguajes. Transición: la segunda llamada, en los otros tres lenguajes, hace algo más.

## Por posición o por nombre: el nombre no cambia el resultado, cambia lo que se lee {fuente="Microsoft (2018e), In this article; Python Software Foundation (2026), 4.9.2. Palabras claves como argumentos; R Core Team (2026a), 10.3 Named arguments and defaults"}

| Lenguaje | El plazo por omisión | La llamada a 24 cuotas |
|---|---|---|
| Pseudocódigo | `n <- 12` | `CuotaFija(10000000, 0.015, 24)` |
| VBA | `Optional ByVal n As Integer = 12` | `CuotaFija(10000000, 0.015, n:=24)` |
| Python | `n=12` | `cuota_fija(10_000_000, 0.015, n=24)` |
| R | `n = 12` | `cuota_fija(10000000, 0.015, n = 24)` |

> El pseudocódigo del curso no tiene argumentos con nombre: su llamada da el plazo por posición.

???
Por posición: el primero para el primer parámetro, el segundo para el segundo. Por nombre: sin importar la posición. `n:=24` dice qué es el 24, y eso importa cuando hay varios opcionales, como muestra la pregunta que sigue. Queda para el material el número de argumentos que no se conoce: `ParamArray` en VBA, `*abonos` en Python y `...` en R (sección 4), y el «ordene los pasos» del abono. Transición: dos opcionales y una llamada por posición.

## Se quería el pago de tres meses con el seguro de siempre. ¿Qué escribe el programa? {.pregunta tipo=E2 columnas=3:2}

```pseudo Una cuota, un seguro y unos meses
Funcion PagoTotal(cuota, seguro <- 15000, meses <- 1)
    Retornar (cuota + seguro) * meses
FinFuncion

Inicio
    Escribir "Pago: ", PagoTotal(900000, 3)
Fin
```

|||

- **a.** Pago: 2745000
- **b.** Pago: 900003
- **c.** Pago: 915000
- **d.** Pago: 2700009

::: respuesta
**b.** Por posición, el 3 va al segundo parámetro, que es el seguro; `meses` conserva su 1. La cuenta es (900 000 + 3) × 1.
:::

???
Es el E2 de la sección; allí cada opción lleva su cuenta. La a es lo que se quería: (900 000 + 15 000) × 3. No hay ningún mensaje de error, porque 3 es un seguro tan válido como cualquier otro número: es el «, 21» de la apertura. Para llegar a `meses` hay que nombrarlo o dar también el seguro. Si la sesión se parte en dos, el corte natural está aquí. Transición: hasta ahora la función usó solo lo que recibió.

# Dónde vive una variable {seccion=cap5}

> Dos analistas trabajan en el mismo libro de macros. Las rutinas de los dos usan una variable llamada `total`. El viernes las juntan. Cuando la segunda pone su total en cero, ¿borra el de la primera?

???
De la respuesta depende si el cierre del mes cuadra. La pregunta de la sección: si dos rutinas usan una variable con el mismo nombre, ¿es la misma variable?

## Cada rutina tiene sus variables: dos con el mismo nombre son dos variables {columnas=3:2 fuente="Microsoft (2019a), In this article"}

```pseudo Dos variables llamadas interes {resaltar=2,7}
Funcion InteresDelMes(saldo, tasa)
    interes <- saldo * tasa
    Retornar interes
FinFuncion

Inicio
    interes <- 0
    cobro <- InteresDelMes(10000000, 0.015)
    Escribir "interes ", interes, ", cobro ", cobro
    //> interes 0, cobro 150000
Fin
```

|||

- La del principal sigue en 0.
- La de la función valió 150 000 y dejó de existir al terminar.
- Lo calculado salió por el único camino: el valor devuelto.

???
Una variable definida dentro de una rutina es local: solo la usa esa rutina. Es la regla que hace posible trabajar con piezas, y la respuesta a los dos analistas. Dura poco: nace en cada llamada y la función no recuerda nada de la anterior. Era lo que pasaba con el parámetro `saldo` de `Abonar`. Transición: hay variables que no son de ninguna rutina.

## Dos llamadas idénticas devuelven 150 000 y 200 000: la función lee una tasa que no recibe {columnas=3:2 fuente="Python Software Foundation (2026), 4.8. Definir funciones; R Core Team (2026a), 10.5 Assignments within functions"}

```pseudo Una tasa y un contador a la vista de todos {resaltar=1,6,12}
Global tasa <- 0.015
Global consultas <- 0

Funcion InteresDelMes(saldo)
    consultas <- consultas + 1
    Retornar saldo * tasa
FinFuncion

Inicio
    Escribir "Primera: ", InteresDelMes(10000000)
    //> Primera: 150000
    tasa <- 0.02
    Escribir "Segunda: ", InteresDelMes(10000000)
    //> Segunda: 200000
Fin
```

|||

- El contador muestra para qué sirve una global: recuerda.
- La tasa muestra lo que cuesta: nada en la llamada dice que cambió.
- Python pide `global` para asignarle; R, `<<-`.

???
Es una pregunta del cuestionario. Una variable global se declara antes de las rutinas; en VBA va en la sección de declaraciones del módulo, y el curso la escribe con `Private`. En Python y en R leer una variable de afuera es libre; asignarle pide decirlo. Asignarle en Python sin `global` no da error: crea una local con el mismo nombre y la global queda como estaba. Se quitó la última escritura, que informa 2 consultas. VBA tiene además `Static`, una local que recuerda (sección 5). Transición: una global que alguien cambia «solo por un momento».

## La simulación es solo una consulta. ¿Qué línea falla, y qué informa el tercer renglón? {.pregunta tipo=E3}

```pseudo Una simulación que no se deshace
 1 Global tasa <- 0.015
 2 Funcion InteresDelMes(saldo)
 3     Retornar saldo * tasa
 4 FinFuncion
 5 Procedimiento SimularMora(saldo)
 6     tasa <- 0.03
 7     Escribir "Con mora: ", InteresDelMes(saldo)
 8 FinProcedimiento
 9 Escribir "Normal: ", InteresDelMes(8000000)
10 Llamar SimularMora(8000000)
11 Escribir "Normal: ", InteresDelMes(8000000)
```

::: respuesta
La **línea 6**: cambia una variable de todo el programa. El tercer renglón informa 240 000, no 120 000.
:::

???
Es el E3 de la sección. En la lámina es la línea 6 porque se quitaron las líneas en blanco, `Inicio` y `Fin`; en el material es la 8. El error es de alcance. Todo interés que se liquide después sale al doble, hasta que alguien note que la tasa cambió, y ningún lenguaje avisa: la asignación es válida en los cuatro. La salida: que `InteresDelMes` reciba la tasa como parámetro y que la simulación le pase 0,03 sin tocar la variable de todos. La traza E1 de la global y las dos locales queda para el material. Transición: la regla.

## Si la función recibe todo lo que usa, para saber qué devuelve basta leer la llamada {.idea}

El curso la llama función pura: con los mismos argumentos devuelve siempre lo mismo.

???
Es criterio del docente: una cuenta se escribe como función pura siempre que se pueda, y las variables de módulo quedan para lo que de verdad es de todo el programa. Comparar `InteresDelMes(saldo, tasa)`, de la sección 2, con `InteresDelMes(saldo)`, de esta. La documentación de VBA da además una razón práctica: las variables de módulo consumen memoria, y recomienda usarlas solo cuando sea necesario. Transición: en Excel, esta regla decide si una celda muestra el número de hoy o el de ayer.

# Funciones para la hoja {seccion=cap6}

> La analista calcula el valor presente con una fórmula larga, escrita a mano en la celda y copiada en cuarenta hojas. Hoy descubre que en todas descontó el flujo de hoy como si llegara dentro de un año.

???
Tiene que corregir cuarenta fórmulas, una por una, y confiar en no saltarse ninguna. Es el viernes de la sección 1, ahora en la hoja. Esta sección es solo de VBA, y todo se ejecutó en Excel para Mac.

## A una `Function` de VBA también la puede llamar una celda {fuente="Microsoft (2025), Creating a simple custom function; Microsoft (2025), Understanding custom function rules"}

```vba Un valor presente para la hoja {resaltar=6,11}
Function MiVPN(ByVal flujos As Range, ByVal tasa As Double) As Double
    Dim k As Long, total As Double

    total = 0
    For k = 1 To flujos.Cells.Count
        total = total + flujos.Cells(k).Value / (1 + tasa) ^ (k - 1)
    Next k
    MiVPN = total
End Function

Range("C1").Formula = "=MiVPN(A1:A5,A7)"
'> Con 0.1: 1087357.42
'> Con 0.12: 621022.17
'> Con 0.15: -21405.01
```

???
No hay nada nuevo que aprender para escribirla: es la `Function` de la sección 2, y lo que cambia es quién recibe el valor. Recibe los flujos como un rango, el `Range` del capítulo 6. El primer flujo es el de hoy: en la primera vuelta el exponente vale 0. Los flujos de A1 a A5 son −10 000 000, 3 000 000, 4 000 000, 4 000 000 y 3 000 000, y la tasa está en A7. La fórmula se escribió una sola vez; después solo cambió A7 y la celda volvió a calcular. Se quitaron `Option Explicit` y la rutina de prueba, de la que quedan la línea de la fórmula y sus tres salidas. La hoja simulada «Una función propia, llamada desde una celda» está en la sección 6. En la barra de fórmulas de ese equipo los argumentos se separan con punto y coma; el material lo muestra y no afirma de qué depende. Transición: leer el tercer número.

## Con la tasa en 0,15 la celda muestra −21 405,01. ¿Qué dice ese número? {.pregunta tipo=E7}

Los cuatro ingresos suman 14 000 000 y hoy se invierten 10 000 000.

- **a.** Que el proyecto pierde 21 405,01: sale más dinero del que entra.
- **b.** Que la función falló: con 4 000 000 a favor no puede dar negativo.
- **c.** Que, descontados al 15 %, los ingresos valen hoy 21 405,01 menos que la inversión.
- **d.** Que no conviene con ninguna tasa: ya salió negativo una vez.

::: respuesta
**c.** La celda divide cada ingreso por 1,15 tantas veces como años falten. A esa tasa no compensan la inversión.
:::

???
Es el E7 de la sección, con las opciones acortadas. Un directivo pregunta si eso quiere decir que el proyecto pierde plata. Sin descontar quedan 4 000 000 a favor. Con 0,12, la misma hoja mostró 621 022,17: el resultado depende de la tasa que reciba la función. Transición: una función de hoja tiene un límite.

## Una función de hoja solo devuelve un valor: al escribir en otra celda, no dio ni la cuota {fuente="Microsoft (2025), Using VBA keywords in custom functions"}

| `CuotaConAviso` calcula la cuota y escribe «Calculado» en E1 | Lo que devolvió | La celda E1 |
|---|---|---|
| Llamada desde la fórmula de una celda | `#VALUE!` | Vacía |
| Llamada desde una rutina de VBA | 916 799,93 | «Calculado» |

> Es la función que hace algo más que devolver un valor. En la hoja, la cuenta que sí sabía hacer tampoco sale.

???
La ayuda dice que una función personalizada no puede cambiar ventanas, fórmulas ni formato, y que con código de acción devuelve `#VALUE!`. Escribir un valor en otra celda no está entre sus ejemplos: se probó, y eso fue lo que pasó en ese equipo. Es una pregunta del cuestionario. Si el libro que tiene el módulo no está abierto, la fórmula da `#NAME?`. Transición: ¿y leer otra celda? Eso sí se le permite, y es peor.

## La celda recalcula cuando cambia algo que la función recibió, no lo que lee por su cuenta {fuente="Microsoft (2019b), In this article"}

```vba La tasa no llega como argumento: la función la busca en A7
Function VPNSinTasa(ByVal flujos As Range) As Double
    VPNSinTasa = VPNConTasa(flujos, Range("A7").Value)
End Function
```

| La fórmula de la celda | Con A7 en 0,1 | Al cambiar A7 a 0,15 |
|---|---|---|
| `=VPNConTasa(A1:A5,A7)` | 1 087 357,42 | −21 405,01 |
| `=VPNSinTasa(A1:A5)` | 1 087 357,42 | 1 087 357,42 |
| `=VPNVolatil(A1:A5)` | 1 087 357,42 | −21 405,01 |

???
`VPNConTasa` es `MiVPN` con otro nombre. Una función que no es volátil se recalcula solo cuando cambian sus variables de entrada, y en la fórmula de la segunda A7 no aparece. La tercera también lee A7 por su cuenta, pero empieza con `Application.Volatile`: se recalcula cada vez que se calcula cualquier celda, y la misma página pide usarlo con moderación. Criterio del docente: entre las dos maneras de que la celda se actualice, prefiere la primera; la fórmula queda diciendo de qué celdas depende. El comentario del bloque pasó a ser su título. El E2 de la sección sigue la historia: al cambiar un flujo de A2, la segunda celda sí recalcula, lee el 0,15 y pasa a 413 377,60 sin que nadie haya tocado la tasa. Transición: el número que quedó.

## Es lo que siguió mostrando la celda de `VPNSinTasa` con la tasa ya en 0,15. Sin aviso {.dato cifra="1 087 357,42"}

Un número calculado con una tasa que ya no está en la hoja.

???
Es la función de la sección 5 que leía una variable global, ahora en Excel: lo que la función lee por su cuenta no está en la llamada. Lo que queda de la sección: conviene que una función de hoja reciba como argumento todo lo que usa. Es una pregunta del cuestionario. Transición: Excel trae sus propias funciones financieras. Volvemos a la pregunta de hoy.

# Casos financieros {seccion=cap7}

> Si Excel ya trae una función de valor presente, ¿por qué da un número distinto del de la función propia?

???
Es la pregunta de la apertura: el analista, con la de Excel, obtuvo 90 909,09; su jefa, con la de la empresa y los mismos tres números, 100 000. Los datos de la sección son inventados.

## La función propia divide el primer flujo por 1: lo toma como de hoy {columnas=3:2}

```pseudo El valor presente, vuelta por vuelta {resaltar=4}
Funcion VPN(Ref flujos, tasa)
    total <- 0
    Para k <- 1 Hasta Longitud(flujos) Hacer
        aporte <- flujos[k] / (1 + tasa) ^ (k - 1)
        total  <- total + aporte
    FinPara
    Retornar total
FinFuncion
```

|||

| Flujo | Entre | Total |
|---|---|---|
| −1 000 000 | 1 | −1 000 000 |
| 660 000 | 1,1 | −400 000 |
| 605 000 | 1,21 | 100 000 |

???
Es la traza E1 de la sección, con la tasa en 0,10: los aportes son −1 000 000, 600 000 y 500 000. En el material el estudiante la completa; aquí va resuelta, y conviene pedir la tercera fila antes de mostrarla. El exponente `k - 1` es el del capítulo 7: en la primera vuelta vale 0. El arreglo lleva `Ref` porque un arreglo entero lo lleva siempre; la función solo lo lee. Se quitó el programa principal. Transición: los mismos tres flujos, a la función de Excel.

## Con los mismos tres flujos, la de Excel dio 90 909,09. ¿De dónde sale la diferencia? {.pregunta tipo=E4}

La llamada fue `WorksheetFunction.NPV(0.1, flujos)`: la misma tasa y el mismo arreglo.

- **a.** De un error de redondeo de la función propia.
- **b.** De que la de Excel usa la tasa mensual y la propia, la anual.
- **c.** De que Excel no tiene en cuenta los flujos negativos.
- **d.** De que la de Excel supone el primer flujo al final del periodo, y la propia, hoy.

::: respuesta
**d.** La de Excel descuenta también el primero: todos quedan un periodo más lejos, y 100 000 ÷ 1,1 = 90 909,09. Ninguna falló.
:::

???
Es la última pregunta del cuestionario, y el comparador E4 de la sección, que muestra las dos rutinas de VBA. Es la respuesta a la pregunta de hoy; volver a las hipótesis anotadas. La ayuda de Excel lo dice: los valores ocurren al final de cada periodo, y si el primer flujo es de hoy hay que sumarlo aparte y no incluirlo. Hecho así, `flujos(1) + WorksheetFunction.NPV(0.1, futuros)` dio 100 000. Las funciones de hoja se llaman desde VBA por el objeto `WorksheetFunction`. Transición: ¿y las otras tres cuentas?

## Cuatro cuentas, la propia frente a la de Excel: dos coinciden y dos no {fuente="Microsoft (2026a), Remarks; Microsoft (2026c), Syntax; Microsoft (2019c), Remarks; Microsoft (2026d), Description"}

| Cuenta | La propia | La de Excel | Qué pasó |
|---|---|---|---|
| Valor presente | 100 000,00 | 90 909,09 | Distinto, con los mismos tres flujos |
| TIR del proyecto A | 25,69 % | 25,69 % | Igual, por caminos distintos |
| Cuota | 916 799,93 | −916 799,93 | La misma cifra, con el signo contrario |
| Tasa efectiva | 19,5618 % | 19,5618 % | Igual |

> Una función de Visual Basic puede llamarse igual que una de Excel y funcionar de otra manera.

???
Son `NPV`, `IRR`, `Pmt` y `Effect`, con los mismos datos que recibieron las propias. La cuota: en las funciones de anualidades de Excel, el dinero que se paga va con signo negativo y el que se recibe, positivo; la rutina dio el préstamo como positivo y la cuota volvió negativa. Esa lectura del signo es del material: la convención está en la página de `Pv`, no en la de `PMT`. La tasa efectiva: 0,18 nominal anual, que es 0,015 por 12, en 12 periodos. Las fórmulas de la cuota y de la tasa efectiva se toman como dadas: el material no las deduce; sus dos funciones están en la sección 7. Transición: la TIR, por dentro.

## La función de la TIR no sabe calcular un valor presente: se lo pide a la otra {columnas=3:2 fuente="Microsoft (2026c), Remarks"}

```pseudo La TIR llama al valor presente {resaltar=6}
Funcion TIR(Ref flujos)
    bajo <- 0
    alto <- 1
    Mientras alto - bajo >= 0.000001 Hacer
        medio <- (bajo + alto) / 2
        Si VPN(flujos, medio) > 0 Entonces
            bajo <- medio
        Sino
            alto <- medio
        FinSi
    FinMientras
    Retornar (bajo + alto) / 2
FinFuncion
```

|||

- La TIR es la tasa que corresponde a un valor presente neto de cero.
- Es la descomposición de la sección 1.
- Busca entre 0 % y 100 %: se lee en sus dos primeras asignaciones.

???
El capítulo 5 la buscó partiendo un intervalo por la mitad, y dentro de ese ciclo tuvo que escribir otro para el valor presente de cada intento. Ahora la búsqueda llama a la función. Excel llega al mismo 25,69 % por otro camino: parte de una estimación, 0,1 si se omite, e itera hasta 20 veces. Una TIR por fuera del intervalo, la propia no la encuentra. Se quitaron el comentario del intervalo, la función `VPN` y el programa principal. Transición: lo que devuelven las dos, con dos proyectos.

## «A es mejor en todo, porque su TIR es más alta». ¿Qué muestran los cuatro números? {.pregunta tipo=E7}

| Proyecto | Inversión de hoy | Valor presente al 10 % | TIR |
|---|---|---|---|
| A | 10 000 000 | 2 148 760,33 | 25,69 % |
| B | 30 000 000 | 2 975 206,61 | 17,32 % |

- **a.** Un error de cálculo: con más TIR, el valor presente tiene que ser mayor.
- **b.** Que son equivalentes: los dos pasan las dos pruebas.
- **c.** Que miden cosas distintas: B deja 826 446,28 más de valor presente.
- **d.** Que B es mejor en todo: invierte más.

::: respuesta
**c.** La TIR es una tasa; el valor presente, pesos de hoy. Nada obliga a que ordenen igual.
:::

???
Es el E7 de la sección, con las opciones acortadas. A pide 10 000 000 y devuelve 7 000 000 en cada uno de los dos años siguientes; B pide 30 000 000 y devuelve 19 000 000 cada año. Los cuatro números salieron iguales en los cuatro lenguajes. Criterio del docente: cuál se elige es materia de un curso de evaluación de proyectos, y el material no tiene una fuente leída para afirmarlo; él miraría primero el valor presente, que está en pesos. Lo que le toca a este capítulo es saber qué calcula cada función, qué supone y qué no dice el número que devuelve. Transición: el cierre.

# Cierre y práctica {seccion=eval}

## Lo que se llevan hoy {.cierre}

- Los 90 909,09 y los 100 000: la función de Excel supone el primer flujo al **final del primer periodo**; la propia, **hoy**. Ninguna falló.
- De una función se lee **qué recibe, qué devuelve y qué toca además**; antes de cambiarla por otra, qué supone.
- Un programa partido en piezas se lee desde `Inicio`, una llamada a la vez.
- Si puede cambiar el dato de quien llama, lo dice su declaración: `Ref`, `ByRef` o ninguna marca.
- La función que recibe todo lo que usa se entiende leyendo la llamada; en la hoja, su celda no se queda con un número viejo.

???
Volver a la pregunta del principio y a las hipótesis anotadas. Las tres preguntas son el gancho de la evaluación del capítulo: le entregan una función de veinte líneas que calcula una provisión y le piden decir si se puede usar en el cierre del mes; se mira su primera línea, dónde entrega el resultado y si le asigna algo a una variable que no es suya.

## Para practicar: los tres interactivos y la evaluación del capítulo

- **La cuota de un crédito, partida en piezas**, en la sección 1.
- **Qué se copia y qué se comparte en una llamada**, en la sección 3.
- **Una función propia, llamada desde una celda**, en la sección 6.
- Las **trazas** de las secciones 3, 5 y 7.
- **Cuestionario integrador** de diez preguntas, con puntuación automática.
- En Moodle: la actividad H5P del capítulo.

???
Los dieciséis ejercicios del material piden interpretar: seguir una llamada momento por momento, anticipar lo que escribe un programa, encontrar la línea que cambia un dato que no debía cambiar. En los bloques de cuatro pestañas conviene mirar al menos dos: en este capítulo los lenguajes difieren justo en cómo se pasa un dato a una rutina. El syllabus remite además a un enlace, a un video y al cuestionario «Funciones VBA» de Moodle, que sirven para practicar. Es el último capítulo. A juicio del docente, lo que queda de los ocho es una manera de leer: buscar por dónde empieza un programa, seguir una llamada a la vez y preguntar, de cada rutina, qué recibe, qué devuelve y qué cambia fuera de sí misma.
