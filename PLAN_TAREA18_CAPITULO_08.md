# Plan · Tarea 18 — Capítulo 8, «Funciones»

**Fecha:** 2026-12-07. **Estado:** aprobado por el docente el 2026-12-07 («Aprobado,
fase 1»), con los tres ajustes que propuso la sesión del capítulo 7 (H8.6, la lectura por
tandas de H4 y la decisión 6). Fase 1 hecha el mismo día (§8). Punto de control 1
aprobado el 2026-12-08 («Aprobado, fase 2»), con sus seis propuestas. Fase 2 hecha el
2026-12-08 (§9). Punto de control 2 aprobado el 2026-12-08 («Aprobado, fase 3»), con sus
cinco propuestas. Fases 3 a 5 hechas el mismo día (§10). Punto de control 3 aprobado el
2026-12-08 («Aprobado, fase 6»). Fases 6 y 7 hechas el mismo día (§11). Punto de control
4 aprobado el 2026-12-08 («Aprobado, fase 8»). Fases 8 y 9 hechas el mismo día; su
resultado está en la §12. Punto de control 5 aprobado el 2026-12-08 («Aprobado, fase
10»), con la decisión de cambiar el arnés. Fase 10 hecha el mismo día; su resultado está
en la §13. Punto de control 6 aprobado el 2026-12-08 («Aprobado, fase 11»), con cuatro
arreglos. Fase 11 hecha el mismo día; su resultado está en la §14. Punto de control 7 aprobado el
2026-12-08 («Aprobado, fase 12»). Lectura crítica final hecha el mismo día (§15); punto de
control final aprobado el mismo día («Sí, fusione y publique»): fusionado a `main` y
publicado en el commit `2e948ad`. Siguen sin respuesta suya: los libros (decisión 5) y la fuente de VPN y TIR
(decisión 6).

**Archivo:** `Material html/08_LPF_Funciones.html`. Esqueleto creado en la fase 1.

**Modelo:** `PLAN_TAREA17_CAPITULO_07.md`. Mismo método: cada sección se escribe una sola
vez, ya con sus citas, su código ejecutado y sus ejercicios probados.

---

## 0. Qué no se reabre

Zotero como autoridad, APA 7 generado, solo se cita lo leído, las seis clases de
afirmación, los ejercicios de interpretación E1–E8, la librería LP-CORE estampada, la
paleta institucional, la pestaña `vba` por defecto en los capítulos 6 a 8, el banco de
Moodle solo en la carpeta del curso (no se sube a GitHub ni se importa a Moodle sin su
orden).

### Datos del syllabus, textuales

Fila «FUNCIONES» de `Syllabus Logica de Programacion Financiera.xlsx`:

| Campo | Texto |
|---|---|
| Contenido | FUNCIONES: tipos según argumentos y retorno, implementación. |
| Estrategia | Cuestionario en Moodle "Funciones VBA" del link y video de Recursos didácticos. |
| Horas | 10 horas |
| Evaluación | Actividad H5P subida en Moodle |
| Recurso | Link «Funciones» de tutorialspoint (`vba_functions.htm`) y video «Curso VBA Excel Procedimientos Function I» (YouTube) |

Resultado de aprendizaje: RA2. El enlace y el video van a «Para practicar»: no respaldan
nada (regla 5 de la política).

### Lo que dice el plan maestro (§5, capítulo 8)

Siete secciones: (1) modularidad, (2) `Sub` frente a `Function` y el valor de retorno,
(3) paso de argumentos, `ByVal` frente a `ByRef`, (4) argumentos opcionales y
`ParamArray`, (5) ámbito de las variables y función pura, (6) UDF visibles desde la hoja,
(7) casos: VPN, TIR, cuota fija y tasa efectiva como UDF, contrastadas con las nativas de
Excel. Tres artefactos: `ByValByRefVisualizer`, `UDFEnAccion`, `DescomposicionSVG`. Ocho
cloze de Moodle. Gancho (§4 bis): una función usada en cuarenta hojas se corrige una vez.

### Lo que hereda del capítulo 7

- Pseudocódigo con casillas desde 1, `[a, b, c]`, `Longitud(x)`, `Para Cada … En … Hacer`,
  `m[fila, columna]`, `Filas(m)`, `Columnas(m)`, `Agregar(arreglo, valor)`.
- VBA con los dos límites declarados (`Dim cuota(1 To 12)`), sin `Option Base`.
- Python con listas, sin `numpy`; R con vectores y `matrix`.
- El código de una traza o de un comparador pasa por `sinSalida`, que es de LP-CORE
  (regla 33).
- Los artefactos no calculan lo que muestran: copian cifras de bloques ejecutados.
- Lo ejecutado y no citado se dice así; lo visto en un solo equipo, también.

## 1. Estado medido (2026-12-07, `main` en `d5b5ab9`)

| Qué | Medida |
|---|---|
| Archivo del capítulo | no existe |
| `index.html` | el capítulo 8 figura como pendiente: «Funciones» |
| `Function`, `ByVal`, `ByRef`, `Optional`, `ParamArray`, `Call`, `Static`, `WorksheetFunction` en el código de los capítulos 1 a 7 | cero apariciones. `Function` solo se nombra en prosa (`06…:4086`, `07…:6691`) |
| Rutinas de VBA de los capítulos 1 a 7 | todas son `Sub` sin parámetros |
| `def` en Python y `function(` en R definidos por el material | ninguno |
| Gramática del pseudocódigo en LP-CORE | ya reconoce `Funcion`, `FinFuncion`, `Procedimiento`, `FinProcedimiento`, `Retornar` y `Llamar` |
| Icono `FunctionSquare` | ya está en LP-CORE |
| Arnés `ejecutar_vba.py` | reconoce `Sub`, `Function` y `Property`, y renombra los procedimientos con sufijo `_b<N>`. Nunca ha corrido un bloque con varias rutinas que se llaman entre sí ni una función llamada desde una celda |
| Referencias en Zotero (`referencias.json`) | 134 |
| Fuentes leídas que tocan el tema | `microsoft2018sub` (leída), `microsoft2026vbal` (leídas solo las secciones 5.6.9.x), `psf2026controlflujo` y `psf2026faq` (leídas para otros pasajes), `rcoreteam2026lenguaje` y `rcoreteam2026introduccion` |
| Páginas de `Function`, `Call`, `ByVal`/`ByRef`, `Optional`, `ParamArray`, ámbito, `Static`, UDF, `Application.Volatile`, `WorksheetFunction`, ni de las funciones financieras de Excel | ninguna en Zotero |
| Libros con capítulo de funciones | Walkenbach 2010, Roman 2002 y Amelot 2007 tienen el acceso sin diligenciar; Joyanes 2003 y Cairó 2005, «impreso». De ninguno hay un pasaje copiado |
| Fuentes de finanzas (VPN, TIR, criterio de elección) | ninguna en Zotero |
| Hilo «La cuota fija como función del capítulo 8» en el vault | abierto desde el 2026-11-19 |
| Banco Moodle | no existe `rmd/cap08` |

## 2. Hallazgos

### H1 · El estudiante lleva siete capítulos llamando funciones que nadie le definió

`MsgBox`, `InputBox`, `UBound`, `Longitud`, `sum`, `len`, `round` y otras. Ha usado
funciones como cajas cerradas y ha escrito solo rutinas `Sub` sin parámetros. Como en los
capítulos 6 y 7, este no presenta el tema desde cero: abre lo que ya se usó. La sección 1
parte de bloques ya publicados (el plan de pagos y la TIR del capítulo 5).

### H2 · Las promesas hechas al capítulo 8 son contrato

| De dónde | Qué promete | Sección que la cumple |
|---|---|---|
| Cap. 5, `2810`, `5212`–`5327`, `5725` | La fórmula de la cuota fija «se toma como dada» y «el capítulo 8 la convierte en una función» | 1 y 7 |
| Cap. 5, `3164` | El VPN de la TIR se calcula con un ciclo dentro del ciclo porque «el pseudocódigo no llama a ninguna función, que son del capítulo 8» | 7 |
| Cap. 6, `4086`–`4089` | `Sub` no devuelve valor y `Function` sí; las funciones son del capítulo 8 | 2 |
| Cap. 6, `5615` | Step Over se aprovecha «cuando una rutina llama a otras» | 2 |
| Cap. 7, `6689`–`6692` | Partir un problema en piezas con nombre, `Sub` frente a `Function`, cómo se pasan los datos y «qué pasa cuando lo que se le pasa es un arreglo» | 1, 2 y 3 |

### H3 · Los cuatro lenguajes no hacen lo mismo, y aquí menos que nunca

| Tema | Lo que hay que decir de cada uno (por verificar en la fuente y ejecutando) |
|---|---|
| `Sub` y `Function` | Solo VBA los separa con dos palabras. En Python y en R todo es función; hay que decir qué devuelve la que «no devuelve nada» |
| `ByVal` y `ByRef` | Solo VBA lo declara. Python y R tienen cada uno su regla, y ninguna es «por valor» ni «por referencia» a secas |
| Opcionales y `ParamArray` | Valores por defecto y número variable de argumentos existen en Python y en R con otra forma |
| Ámbito | Niveles de procedimiento y de módulo en VBA; reglas propias en Python y en R |
| UDF | Solo VBA y Excel. Un solo lenguaje, como la sección 5 del capítulo 6 y la 6 del 7, y se dice por qué |

La sección 3 no se puede traducir línea por línea: el mismo programa da resultados
distintos según el lenguaje, y esa diferencia es el contenido. El pseudocódigo necesita
una convención propia para decir cómo se pasa un argumento (decisión 1).

### H4 · Casi no hay fuentes leídas

Hay que leer e importar, a ojo, entre 25 y 35 páginas, pero no todas antes del primer
punto de control. **En la fase 1 se lee solo lo que necesitan las decisiones 1 y 2 y la
sección 3:** `Function`, la llamada de procedimientos, `ByVal` y `ByRef` (con el caso
del arreglo como argumento) y cómo pasan los argumentos Python y R; a ojo, entre 8 y 12
páginas. Lo demás se lee en la fase de su sección. Cada tanda trae su lista para Zotero,
con el identificador verificado de cada página, y se presenta antes de importar. Temas
por buscar:

- **Microsoft, lenguaje VBA:** instrucción `Function`; instrucción `Call`; llamar
  procedimientos `Sub` y `Function`; escribir un `Sub` y una `Function`; argumentos con
  nombre y opcionales; `ParamArray`; pasar argumentos de forma eficiente (`ByVal` y
  `ByRef`); `IsMissing`; ámbito y visibilidad; vida de las variables; `Static`; `Public` y
  `Private`; `Exit`; el error de tipo en un argumento `ByRef`. De MS-VBAL, las secciones de
  declaración de procedimientos y de paso de parámetros.
- **Microsoft, Excel:** funciones personalizadas (qué puede y qué no puede hacer una
  función llamada desde una celda); `Application.Volatile`; el objeto `WorksheetFunction`
  y sus métodos de valor presente, tasa interna, pago y tasa efectiva; las páginas de
  ayuda de las funciones de hoja correspondientes.
- **Python:** del tutorial, definir funciones, valores por defecto, argumentos por
  palabra clave y listas de argumentos; ámbitos y espacios de nombres; de las preguntas
  frecuentes, cómo se pasan los argumentos. Dos de esas páginas ya están en Zotero y solo
  hay que leer las secciones nuevas.
- **R:** de *R Language Definition*, funciones, evaluación de argumentos y ámbito; de
  *An Introduction to R*, escribir funciones propias. Las dos ya están en Zotero.
- **Libros:** solo se citan si usted hace llegar las páginas (decisión 5).

### H5 · La sección 7 hace afirmaciones de finanzas sin fuente

El E7 del plan maestro pregunta cuál de dos proyectos se elige con VPN positivo y TIR
distinta. La respuesta es un criterio de evaluación de proyectos, y en Zotero no hay
nada que lo respalde. Es la misma situación de la matriz de covarianzas del capítulo 7
(decisión 6). Lo que sí cabe sin fuente de finanzas: datos inventados y declarados, la
aritmética a la vista y la comparación ejecutada entre la función propia y la nativa.

### H6 · Comparar con las funciones nativas depende de convenciones que hay que leer

El E4 del plan maestro (UDF propia frente a la nativa: ¿dan lo mismo?, ¿cuándo difieren?)
solo se puede escribir después de leer en la ayuda de Excel qué convención usa cada
función (en qué periodo descuenta el primer flujo, qué signo devuelve un pago, cuándo se
rinde una búsqueda iterativa) y de ejecutar las dos en Excel. Ninguna diferencia se
afirma de memoria. Si una no aparece documentada, se muestra como ejecutada y se dice así.

### H7 · El syllabus pide una clasificación que el plan maestro no nombra

«Tipos según argumentos y retorno»: con o sin argumentos, con o sin valor devuelto. Cabe
en la sección 2 como una tabla de dos por dos con un ejemplo de cada casilla. El título
del plan maestro no cambia.

### H8 · Las herramientas no han pasado nunca por este tipo de código

Se mide en la fase 1, antes de escribir ninguna sección:

1. `ejecutar_vba.py` con un bloque de varias rutinas que se llaman entre sí: si el
   sufijo `_b<N>` renombra también las llamadas, y qué pasa con una variable de módulo,
   con `Static` y con `Optional`.
2. Una función llamada desde una celda. El arnés lee la ventana Inmediato; una UDF
   devuelve su valor a la hoja. Hay que ver si basta con escribir la fórmula desde VBA y
   leer el valor de la celda, y qué separador de argumentos acepta el Excel de este equipo.
3. `ejecutar_salidas.py` con definiciones de función en Python y en R.
4. `TablaTraza` con una traza que cruza dos rutinas (las variables de quien llama y las
   de la función, a la vez). Si no sirve tal cual, la traza se arma con columnas de los
   dos ámbitos; si eso tampoco alcanza, es un cambio de LP-CORE y se decide en el punto
   de control 1.
5. La gramática del pseudocódigo: si la convención de la decisión 1 pide una palabra
   que LP-CORE no resalta, añadirla obliga a reestampar los siete capítulos.
6. **El mismo arreglo pasado a una función en los cuatro lenguajes,** modificado dentro
   y leído después por quien llama. Queda por comprobar si VBA admite un arreglo como
   parámetro `ByVal`: se lee en la documentación de Microsoft y se ejecuta en Excel; hoy
   no está verificado y no se afirma. Si no lo admite, el caso que prometió el capítulo 7
   es justo el que rompe «por valor salvo marca `Ref`» y «siempre `ByVal` o `ByRef`».
   Por eso las decisiones 1 y 2 se cierran en el punto de control 1, con esta medida a
   la vista, y no antes.

### H9 · `UDFEnAccion` no puede ser una hoja donde se escribe cualquier fórmula

Una hoja simulada que acepte lo que el estudiante teclee tendría que calcular en
JavaScript, y sus cifras no saldrían de Excel. Contradice la regla que dejó el
capítulo 7. Es la decisión 3.

### H10 · Es el último capítulo

La evaluación no tiene un «Lo que viene». Cierra el curso: hay que decidir qué va ahí
(decisión 8). Y al cerrar se cotejan el punto de control E del plan maestro (las 34 horas
del RA2, todo el VBA ejecutado en Excel) y las promesas de los siete capítulos que sigan
abiertas en el vault.

## 3. Decisiones que le pido

1. **Cómo dice el pseudocódigo que un argumento se pasa por valor o por referencia.**
   Recomiendo: `Funcion nombre(a, b)` … `Retornar x` … `FinFuncion`, y
   `Procedimiento` … `FinProcedimiento` para la rutina que no devuelve nada; los
   argumentos se pasan por valor salvo que el parámetro lleve la marca `Ref`. Así el
   pseudocódigo dice lo mismo que el VBA con `ByVal` y `ByRef` escritos. La palabra exacta
   de la marca se fija en el punto de control 1, con la medida de H8.5. Alternativa: que
   el pseudocódigo no distinga y la sección 3 sea solo de los tres lenguajes. **Hoy solo
   le pido la dirección; la convención se cierra en el punto de control 1,** con la
   medida del arreglo (H8.6).
2. **`ByVal` y `ByRef` en el VBA del curso.** Recomiendo escribir siempre uno de los dos,
   como se escriben siempre los dos límites de un arreglo, y enseñar lo que pasa cuando
   no se escribe ninguno solo para leer macros ajenas (y como el E3 del plan maestro).
   También se cierra en el punto de control 1: depende de lo que VBA permita con un
   arreglo (H8.6).
3. **`UDFEnAccion`.** Recomiendo una hoja simulada con fórmulas y argumentos elegidos de
   una lista, cuyos resultados se copian de la ejecución en Excel; o una hoja libre que
   calcula en el navegador, declarada como simulación.
4. **Importar a Zotero** las páginas de H4 por tandas: la de la fase 1 y luego la de
   cada sección, cada una con su lista presentada antes de importar.
5. **Los libros.** ¿Puede hacerme llegar el capítulo de funciones o subprogramas de
   Joyanes 2003 o Cairó 2005, o el de procedimientos `Function` de Walkenbach 2010 (fotos
   o escaneo)? Si no llegan, van a «Para profundizar» sin citarse y no se vuelve a
   preguntar. La misma pregunta quedó sin respuesta en el capítulo 7.
6. **VPN frente a TIR (el E7 de la sección 7).** Primero le pido una fuente: ¿puede
   aportar el capítulo de un texto de evaluación de proyectos o de matemáticas
   financieras que trate la elección entre proyectos con VPN y TIR? Con las páginas,
   entra a Zotero, se lee y la sección 7 queda citada. Si no hay fuente antes de la fase
   de esa sección, el respaldo es el de antes: caso con datos inventados, mostrar que
   los dos indicadores pueden ordenar distinto dos proyectos y redactar el criterio de
   elección como criterio del docente.
7. **Las siete secciones del plan maestro,** ¿se mantienen? Recomiendo mantenerlas, con
   la tabla de H7 en la sección 2 y el arreglo como argumento en la 3. La recursividad no
   está en el syllabus ni en el plan maestro: recomiendo dejarla fuera.
8. **El cierre del curso** en la evaluación, en lugar de «Lo que viene». Recomiendo un
   recuadro corto que recorra los ocho capítulos con remisiones cotejadas, sin anunciar
   nada que el curso no tenga.
9. **El ritmo de los puntos de control.** Recomiendo agrupados: tras la fase 1, tras los
   artefactos, tras la sección 3 (el tono y el concepto más difícil), tras la 5, tras la
   7 y el final.
10. **El banco.** Borradores en el vault y copia a `Banco Moodle/` con su orden, como en
    los capítulos 6 y 7; sin push. La actividad H5P y el cuestionario de Moodle que nombra
    el syllabus son suyos: este plan no los produce.

## 4. Fases

Una rama por fase, cada una sobre la anterior, desde `claude/mystifying-hofstadter-781c4b`.
Nada se fusiona a `main` hasta el cierre.

- **Fase 0 — Plan.** ⏸ Punto de control 0 (este documento).
- **Fase 1 — Inventario, fuentes, archivo y medidas.** Notas de hilo por cada promesa de
  H2; lectura de la primera tanda de H4 (lo que piden las decisiones 1 y 2 y la
  sección 3), con sus pasajes copiados en el vault y cotejados contra la página; lista
  para importar a Zotero (se presenta, no se importa); ficha `Cap 08` y conceptos;
  archivo creado desde `lp-base.html` con la demostración retirada, `CONFIG` y
  `curriculum` contra la fila del syllabus; las seis medidas de H8; convención del
  pseudocódigo y regla de `ByVal`/`ByRef` propuestas con esas medidas; reparto fino de
  ejercicios. Escribir en el vault desde este worktree pide su permiso.
  ⏸ **Punto de control 1.** Aquí se para.
- **Fase 2 — Los tres artefactos**, locales del capítulo, con datos ejecutados en los
  cuatro lenguajes (VBA en Excel). Sondas a 320 y 375 px. ⏸ Punto de control 2.
- **Fases 3 a 9 — Una sección por fase**, con la lectura de sus fuentes y su lista para
  Zotero al empezar, motivación, texto citado, código ejecutado
  en los cuatro lenguajes, ejercicios conducidos hasta el veredicto con respuesta buena
  y mala, verificador sin contexto para las frases citadas, notas del vault y registro
  de afirmaciones. ⏸ Tras las fases 5, 7 y 9 (decisión 9).
- **Fase 10 — Portada, evaluación, glosario y cierre del curso.** E6, cuestionario de
  diez respondido entero, tabla de convenciones del pseudocódigo de funciones.
- **Fase 11 — Coherencia hacia atrás, banco y teléfono.** Promesas de H2 cotejadas y sus
  hilos cerrados; las frases de los capítulos 5, 6 y 7 que digan «según el plan del
  curso» sobre el capítulo 8, revisadas contra lo escrito; ocho borradores de cloze en el
  vault; todo el VBA en Excel; sondas en sus modos; recorrido en el iPhone; `index.html`.
- **Fase 12 — Lectura crítica final y fusión.** Lectores sin contexto que recalculan las
  cifras de la prosa, los ejercicios y los distractores; punto de control E del plan
  maestro. ⏸ Punto de control final.

## 5. Secciones y cuota de ejercicios — distribución tentativa

| | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 |
|---|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| Cuota del curso | 3–4 | 2–4 | 2 | 1–2 | 1–2 | 1 | 2 | 1–2 |
| Previsto | 3 | 3 | 2 | 2 | 1 | 1 | 2 | 2 |

| Sección | Contenido | Artefacto | Ejercicios previstos |
|---|---|---|---|
| 1 · Modularidad | La fórmula de la cuota repetida en varias rutinas del capítulo 5; partir en piezas con nombre | `DescomposicionSVG` | E8 |
| 2 · `Sub` y `Function` | Valor devuelto; cómo se llama cada una; la tabla de H7; Step Over | — | E2, E8 (cinco escenarios) |
| 3 · Paso de argumentos | `ByVal` y `ByRef`; qué hace Python y qué hace R; el arreglo como argumento | `ByValByRefVisualizer` | E1, E2, E3 (`ByRef` sin querer) |
| 4 · Opcionales y `ParamArray` | Valor por defecto, argumento omitido, argumentos con nombre, número variable | — | E2, E5 |
| 5 · Ámbito y función pura | Variable local, de módulo, `Static`; la función que depende de algo que no recibe | — | E1, E3 |
| 6 · UDF (solo VBA) | Llamar la función desde una celda; lo que una UDF no puede hacer; recálculo | `UDFEnAccion` | E4 (propia frente a nativa) |
| 7 · Casos financieros | Cuota fija, VPN, TIR que llama al VPN, tasa efectiva; contraste con las nativas | — | E1, E4, E7 ×2 |
| Evaluación | Cuestionario de diez, glosario, cierre del curso | — | E6 |

Fijos por el plan maestro: el E3 de `ByRef`, el E4 de la UDF frente a la nativa, el E8 de
los cinco escenarios y el E7 de VPN y TIR. El reparto fino se fija en el punto de
control 1.

**Cloze de Moodle (8, del plan maestro):** valor devuelto, variable de quien llama tras
`ByRef`, lo mismo con `ByVal`, `Sub` o `Function`, alcance de una variable de módulo,
resultado de una UDF de VPN, argumento opcional omitido, orden de evaluación con
funciones anidadas. Cada clave se rehace ejecutando el código impreso.

## 6. Riesgos

| | Riesgo | Qué se hace |
|---|---|---|
| R1 | Capítulo apoyado solo en documentación del fabricante | Decisión 5; se declara en la ficha |
| R2 | Afirmaciones de finanzas sin fuente en la sección 7 | Decisión 6 (primero se pide la fuente) y H6 |
| R8 | La sección 4 (opcionales y `ParamArray`) es la más delgada frente al syllabus | Puede quedar corta; se mira en el punto de control 1 si se funde con la 2 o la 3 |
| R3 | La sección 3 dice de Python o de R algo que solo es cierto de VBA | Cada lenguaje, con su fuente leída y su ejecución; verificador sin contexto |
| R4 | El arnés no ejecuta rutinas que se llaman, o una UDF desde la celda | Se mide en la fase 1; si hay que cambiar `ejecutar_vba.py`, con su prueba negativa y en el README |
| R5 | La traza de dos ámbitos o la marca del pseudocódigo obligan a tocar LP-CORE | Se mide en la fase 1 y se decide en el punto de control 1 |
| R6 | Las ejecuciones en Excel piden control de pantalla y que usted esté presente | Se agrupan al final de cada fase; Excel se cierra sin guardar al terminar |
| R7 | Otras sesiones trabajan en el repositorio | Rama propia; `git add` con rutas explícitas |

## 7. Lo que este plan no hace

- No sube el banco a GitHub ni toca Moodle; no produce la actividad H5P.
- No importa nada a Zotero sin presentarle antes la lista.
- No cambia LP-CORE ni el arnés sin decidirlo en un punto de control.
- No escribe en el vault desde el worktree sin su permiso.
- No trata recursividad, clases ni manejo de errores dentro de funciones, salvo que
  usted lo pida.

## 8. Fase 1 — resultado (2026-12-07), para el punto de control 1

Rama `claude/cap08-fase1`.

### Hecho

- **Archivo.** `08_LPF_Funciones.html` creado desde `lp-base.html`, con la demostración
  retirada (ningún identificador de la plantilla queda), `CONFIG` contra la fila
  «FUNCIONES» del syllabus (10 horas, RA2) y siete secciones vacías. `migrar.py` lo da
  al día; `estampar_referencias.py` le quitó la isla de la plantilla. Sonda `file` y
  `320`: nueve lecciones, cero errores. El verificador marca 12 fallos, todos por vacío
  (cuota y motivaciones); los siete capítulos publicados siguen en verde. No está
  enlazado desde `index.html`.
- **Lectura, primera tanda.** 13 páginas (9 de Microsoft Learn, 2 de docs.python.org y
  2 manuales de R), 75 pasajes con localizador, 142 fragmentos comprobados por código
  contra el HTML descargado, con prueba negativa (un pasaje alterado no pasa). Ocho
  páginas son nuevas para Zotero; cinco ya estaban. **No se importó nada.**
- **Inventario de promesas.** Las cinco de H2, cotejadas línea por línea.

### Las seis medidas de H8

| | Medida | Resultado |
|---|---|---|
| 1 | Arnés con rutinas que se llaman | El sufijo `_b<N>` renombra definiciones, llamadas y la asignación del valor devuelto. `Optional`, argumentos con nombre, `Static` y `ParamArray` corren. **Falla** con una variable de módulo (hueco 1) |
| 2 | Función llamada desde una celda | Funciona: se escribe la fórmula desde VBA y se lee el valor de la celda; la celda recalcula al cambiar la que usa. **Falla** con el nombre renombrado (hueco 2). No se midió el separador de argumentos: va en la fase de la sección 6 |
| 3 | `ejecutar_salidas.py` con funciones | Corre Python y R con `def` y `function` sin cambios |
| 4 | `TablaTraza` con dos ámbitos | Sirve tal cual: las columnas son libres, así que una traza puede llevar las variables de quien llama y las de la función. LP-CORE no se toca |
| 5 | Gramática del pseudocódigo | `Funcion`, `FinFuncion`, `Procedimiento`, `FinProcedimiento`, `Retornar` y `Llamar` ya se resaltan. `Ref` no. Tampoco se resaltan `Cada` ni `En`, que el capítulo 7 ya usa: una palabra sin color tiene precedente y no obliga a reestampar |
| 6 | El mismo arreglo, en los cuatro lenguajes | Ver abajo |

**Medida 6, ejecutada** (Python y R de este equipo; Excel para Mac de este equipo):

| Caso | VBA | Python | R |
|---|---|---|---|
| La rutina cambia una casilla del arreglo recibido | Quien llama ve el cambio, con `ByRef` y sin escribir nada | Quien llama ve el cambio | Quien llama no lo ve, hasta que asigna lo devuelto |
| Arreglo como parámetro `ByVal` | No compila: «Array argument must be ByRef», al terminar de escribir la línea | no aplica | no aplica |
| Proteger el arreglo | Copiado a un `Variant` y pasado `ByVal`, el original no cambia | Reasignar el parámetro dentro no cambia la lista de quien llama | Es lo que hace siempre |
| Un dato suelto | `ByVal` no lo cambia; `ByRef` y sin palabra, sí; entre paréntesis propios, no | No cambia | No cambia |

Lo confirma la documentación leída: Microsoft dice que un arreglo entero «must be passed
ByRef» y que `ByRef` es el valor por omisión; el tutorial de Python, que los argumentos
se pasan por valor «donde el valor es siempre una referencia a un objeto»; *R Language
Definition*, que la semántica es de llamada por valor.

### Huecos de las herramientas

1. **El arnés no compila si un bloque declara una variable de módulo.** Deja la
   declaración donde está, después de los procedimientos de la cabecera, y VBA responde
   «Only comments may appear after End Sub, End Function, or End Property». El guion
   renombraba esas variables desde siempre, pero ningún capítulo había traído una. Sin
   arreglo, la sección 5 (ámbito) no se puede auditar. Un prototipo que sube las
   declaraciones a la cabecera del módulo corrió bien en Excel (arnés `c07cec602a`); está
   fuera del repositorio. `ejecutar_vba.py` no se tocó.
2. **El arnés no renombra dentro de las cadenas**, y hace bien, pero una fórmula
   `"=Doble(21)"` escrita desde VBA queda apuntando a un nombre que ya no existe y la
   celda da `Error 2029`. Con el nombre renombrado a mano dio 42. La sección 6 necesita
   una salida: que el guion renombre las fórmulas marcadas, o que los bloques de UDF
   vayan en un arnés propio sin sufijo.
3. **Un `comparar` colgado tumbó Excel.** Con el error de compilación del hueco 1, Excel
   mostró el aviso y el guion esperó sin límite. Al detener el proceso y pulsar Reset en
   el editor, Excel se cerró con el informe de errores de Microsoft. Solo estaba abierto
   el libro de pruebas. Conviene que `comparar` tenga un tiempo máximo y diga que mire la
   pantalla.
4. **`preparar` pisa el portapapeles** sin avisar. Se guardó y se devolvió a mano.
5. **Error en la documentación de Microsoft**, por si se cita: en «Passing arguments
   efficiently» el texto dice «variable S» donde el ejemplo usa `N`; y el ejemplo de
   `ParamArray` de «Function statement» supone límite inferior 1 para el arreglo, lo que
   hay que ejecutar antes de afirmarlo.
6. **Mis sondas declararon mal dos cosas**, y las herramientas las cazaron: R imprime el
   valor devuelto por una función llamada sola en la consola, y `Debug.Print` de un
   número deja el espacio del signo.

### Lo que propongo cerrar en este punto de control

1. **Decisión 1, la convención del pseudocódigo.** `Funcion nombre(a, b)` … `Retornar x`
   … `FinFuncion`; `Procedimiento nombre(a, b)` … `FinProcedimiento`; un dato suelto se
   pasa por valor salvo que el parámetro lleve `Ref`; **un arreglo entero lleva siempre
   `Ref`**, como en VBA, y la rutina que no deba cambiarlo simplemente no lo cambia.
   `Ref` queda sin color, como `Cada` y `En`.
2. **Decisión 2, el VBA del curso.** `ByVal` escrito en todo dato suelto; `ByRef` escrito
   cuando la rutina debe cambiar el dato de quien llama, y siempre en un arreglo (VBA no
   admite otra cosa). La rutina sin ninguna de las dos palabras aparece solo para leer
   macros ajenas y en el E3.
3. **El arnés.** Llevar el prototipo del hueco 1 a `ejecutar_vba.py`, con su prueba
   negativa y su línea en el README, y poner tiempo máximo a `comparar` (hueco 3). El
   hueco 2 se decide al llegar a la sección 6.
4. **Zotero.** Importar las ocho páginas nuevas de la tanda.
5. **El vault.** Permiso para copiar la ficha `Cap 08`, la lectura y el cierre parcial
   del hilo de la cuota fija, que están preparados fuera del vault.
6. **Reparto de ejercicios.** Se confirma el de la §5; el E2 de la sección 3 es el del
   arreglo. La sección 4 se mantiene como sección corta: opcionales, argumentos con
   nombre y número variable tienen equivalente en Python y en R.

### Dónde está lo que no va en el repositorio

En la carpeta de notas de las sesiones, fuera del repositorio: `cap08-fase1_lectura/`
(`lectura.md`, `fuentes.json`, `descargas.tsv`, guiones), `cap08-fase1_medidas/` (los
bloques de sonda, la salida de Excel y el prototipo del arnés),
`cap08-fase1_para-el-vault/` (ficha y propuesta para Zotero) y la captura del error de
compilación.

## 9. Fase 2 — resultado (2026-12-08), para el punto de control 2

Rama `claude/cap08-fase2`, sobre la de la fase 1. Sin fusionar.

### Lo que se cerró del punto de control 1

- **Arnés de VBA.** `ejecutar_vba.py` sube a la cabecera del módulo las declaraciones de
  módulo de cada bloque, y `comparar` espera a Excel dos minutos (`--espera` lo cambia) y
  manda a mirar la pantalla. Prueba negativa y explicación, en el README. Los siete
  capítulos publicados producen el mismo arnés que antes, byte a byte (`565322daa1`).
- **Zotero, tanda 16.** Las ocho páginas de Microsoft, en versión inglesa.
  `referencias.json` pasó de 134 a 142 entradas; las ocho claves, una sola vez. Zotero
  tenía seleccionada la colección de otro curso: se cambió y se comprobó el identificador
  y el padre antes de enviar.
- **Vault.** Ficha `Cap 08 Funciones`, la lectura del 2026-12-07, las medidas, las ocho
  notas de fuente, el registro de la tanda y una nota en el hilo de la cuota fija, que
  sigue abierto.
- **Convención del pseudocódigo y regla de `ByVal` y `ByRef`:** aplicadas en los bloques
  de esta fase.

### Los tres artefactos

Locales del capítulo; LP-CORE no se tocó. Ninguno calcula lo que muestra. Están puestos
en las secciones 1, 3 y 6, todavía vacías, junto al código que produjo sus cifras.

| Artefacto | Sección | Qué hace | De dónde salen sus datos |
|---|---|---|---|
| `DescomposicionSVG` | 1 | Cinco cajas y cinco flechas: el plan de pagos del capítulo 5 partido en cuatro funciones y un programa principal. Al elegir una caja dice qué recibe, qué devuelve, a quién llama y quién la llama | `DESCOMPOSICION`, cuatro lenguajes. Cuota 916 799,93 e intereses 1 001 599,15, los del capítulo 5 |
| `ByValByRefVisualizer` | 3 | Dos paneles, quien llama y la rutina, y cuatro momentos por llamada. Diez casos: tres del pseudocódigo, tres de VBA, dos de Python y dos de R | `PASO_ARGUMENTOS`, cuatro lenguajes |
| `UDFEnAccion` | 6 | Hoja simulada con una fórmula y tres tasas para elegir. Muestra qué rango llega a cada parámetro y lo que devolvió la función | `UDF_HOJA`, solo VBA |

**`UDFEnAccion` cambió respecto del plan maestro** (decisión 3): no es una hoja donde se
escribe la fórmula. La fórmula es una y la tasa se elige de una lista, porque una hoja
libre tendría que calcular en el navegador.

**Los cuatro bloques de `PASO_ARGUMENTOS` no dicen lo mismo:** el pseudocódigo y VBA
tienen tres llamadas (por valor, por referencia, arreglo) y Python y R dos, porque no
eligen cómo pasa un dato suelto. La regla 25, que coteja el pseudocódigo con Python,
lleva este bloque en `COTEJO_DISTINTO`, con su prueba negativa.

### Comprobado

- **Python y R:** `ejecutar_salidas.py`, cuatro bloques, coinciden.
- **VBA en Excel para Mac, arnés `efe2267a7d`:** los tres bloques del capítulo y dos de
  sonda con variable de módulo, `Const` y `Type` coinciden. Solo cambia la coma decimal
  regional. Excel quedó cerrado sin guardar.
- **Medido en Excel para la sección 6:** la barra de fórmulas de este equipo separa los
  argumentos con «;» (`FormulaLocal`) aunque desde VBA se escriba con «,»; con el cálculo
  en automático la celda de la fórmula cambió sola al cambiar la tasa.
- **Navegador, por DOM:** los 20 estados del grafo (cinco piezas por cuatro lenguajes) y
  el teclado; los 40 momentos del visualizador; las tres tasas y las celdas de la hoja.
  A 320 px, ningún estado de los tres se sale del ancho (con su prueba negativa) y los
  botones del visualizador no cambian de sitio entre un momento y otro.
- **Sondas** `file`, `320` y `375`: nueve lecciones, cero errores.
- **Verificador:** los siete capítulos publicados en verde; el 8, con los mismos 12
  fallos por vacío.

### Huecos de las herramientas

1. **Sigue abierto el de la fórmula** (hueco 2 de la fase 1). Para ejecutar `UDF_HOJA`
   el nombre de la función se cambió a mano dentro de la cadena, en el módulo pegado.
   Con el arnés tal cual, ese bloque da `Error 2029` y `comparar` lo marca como distinto.
   Propuesta: que el guion ponga el sufijo también dentro de una cadena que empieza por
   `"=`, y solo al nombre de una rutina del bloque seguido de paréntesis.
2. **El ⌘V no llegó al editor de Visual Basic** ni con control de pantalla: escribió una
   «v». Se pegó con el menú Edit › Paste. Queda dicho aquí para la próxima ejecución.
3. **La solicitud de acceso a Zotero venció sin respuesta.** La colección se seleccionó
   con el enlace propio de Zotero (`zotero://select/library/collections/…`), sin
   controlar la ventana, y es más directo que el clic: queda en el registro de tandas
   del vault.
4. **La letra del grafo quedaba de 8 px a 320 px.** Se agrandó a unos 10 px. La sonda no
   mide tamaños de letra dentro de un SVG.
5. **`preparar` sigue pisando el portapapeles sin avisar** (hueco 4 de la fase 1). Se
   guardó y se devolvió a mano; no se cambió el guion.

### Provisional, para decidir con las secciones

- En pseudocódigo, las rutinas van antes de `Inicio` y un procedimiento se llama con
  `Llamar Nombre(argumentos)`.
- Las frases del visualizador sobre qué se copia y qué se comparte en cada lenguaje
  todavía no tienen nota de afirmación: se citan al escribir la sección 3, con los
  pasajes leídos el 2026-12-07. Si un verificador sin contexto pide cambiar una, cambia
  la frase del artefacto.
- El nombre `FactorAnualidad` y el recargo del 5 % de `ConMora` son elecciones de esta
  fase; se pueden cambiar sin tocar los componentes.

### Observaciones de la sesión del capítulo 7

Llegaron el 2026-12-08, enviadas a pedido del docente, cuando el punto de control 1 ya
estaba aprobado y la fase 2 hecha. No son una aprobación ni la piden; quedan aquí,
cotejadas con lo que se hizo, para decidir con el documento al día.

1. **`UDFEnAccion` no cabía en la fase 2**, porque dependía del hueco de la fórmula y
   del separador de argumentos sin medir. *Resuelto a medias.* El separador se midió en
   esta fase («;», coma decimal, cálculo automático) y es el que muestra el artefacto. El
   hueco de la fórmula sigue abierto: el bloque `UDF_HOJA` se ejecutó con el módulo
   corregido a mano, así que `comparar` todavía no lo puede auditar solo. Es la
   propuesta 2 de abajo, y por eso va antes de la sección 6.
2. **La pestaña de R cuando la rutina modifica un arreglo con `Ref`.** *Vigente.* El
   bloque `PASO_ARGUMENTOS` ya lo escribe de la única forma que funciona en R (la
   función devuelve el vector y quien llama lo recibe en otra variable; ejecutado), pero
   la convención del pseudocódigo no lo dice. Propuesta 4.
3. **Un dato entre paréntesis propios no cambia aunque el parámetro sea `ByRef`.**
   *Vigente.* Hoy solo está en la tabla de la medida 6; ni el visualizador ni el bloque
   lo muestran. Propuesta 5.
4. **Cuál espera quedó sin límite en `comparar`.** *Corrección a este plan.* Ninguna: la
   llamada a `osascript` ya tenía 600 segundos de AppleScript y 660 del proceso. El
   hueco 3 de la §8 decía «esperó sin límite» y no es exacto; lo detuve antes de los
   diez minutos. El cambio de esta fase no añadió un límite: lo bajó a 120 segundos, lo
   hizo configurable con `--espera` y puso el mensaje que manda a mirar la pantalla. El
   `while True` de la línea 123 recorre texto, no espera a Excel.
5. **Presentar la lista de las ocho páginas antes de importar.** *Ya ocurrió:* la lista
   estaba en la propuesta 4 del punto de control 1, que el docente aprobó, y la tanda 16
   se importó después. Las ocho claves están en la bitácora y en `referencias.json`.

### Lo que propongo cerrar en este punto de control

1. **Los tres artefactos**, tal como están, para escribir sobre ellos las secciones.
2. **El hueco de la fórmula:** hacer el cambio propuesto en `ejecutar_vba.py`, con su
   prueba negativa, antes de la sección 6.
3. **Seguir con la fase 3** (sección 1, «Partir el problema en piezas»), y parar tras la
   fase 5, como dice la decisión 9.
4. **Añadir a la convención del pseudocódigo** la traducción a R de un arreglo `Ref`
   que la rutina modifica: en R la función devuelve el arreglo y quien llama asigna lo
   devuelto. La sección 3 lo muestra con el bloque que ya existe.
5. **Los paréntesis propios frente a `ByRef`, en la sección 3:** un bloque ejecutado en
   Excel y un párrafo, solo si alguna de las páginas ya leídas lo dice; si no, se lee la
   fuente antes de escribirlo o queda como resultado ejecutado, sin cita.

## 10. Fases 3 a 5 — resultado (2026-12-08), para el punto de control 3

Rama `claude/cap08-fase2`, la misma de la fase 2. Sin fusionar.

### Lo que se cerró del punto de control 2

- **El arnés y las fórmulas.** `ejecutar_vba.py` pone el sufijo también dentro de una
  cadena que empieza por `=`, y solo al nombre de un procedimiento del bloque seguido de
  paréntesis. Prueba negativa por código y explicación, en el README. El arnés de los
  capítulos 1 a 7 es el mismo, byte a byte (`565322daa1`, 93 bloques).
- **R y el arreglo con `Ref`.** La sección 3 lo dice y lo muestra: el E2 pregunta qué
  escribe la traducción línea por línea, y después va la forma de R, que devuelve el
  vector y asigna lo devuelto.
- **Los paréntesis propios.** La página «ByRef argument type mismatch», leída el
  2026-12-07, lo dice: va citada, con un bloque de VBA.

### Las tres secciones

| Sección | Contenido | Citas | Ejercicios |
|---|---|:-:|---|
| 1 · Partir el problema en piezas | La línea de la cuota repetida en el capítulo 5; qué es una función; cómo se lee un programa con piezas; qué se gana y qué cuesta | 4 | E8 |
| 2 · Sub y Function | Devolver o hacer; cómo devuelve cada lenguaje; cómo se llama cada una; la tabla del syllabus (argumentos y retorno); Step Over, por remisión al capítulo 6 | 9 | E2, E8 (cinco tareas) |
| 3 · Cómo se pasan los argumentos | Parámetro y argumento; copiar o compartir; `ByVal` y `ByRef` siempre escritos; Python y R; el arreglo entero; los paréntesis propios | 8 | E1, E2, E3 |

Seis bloques de código nuevos (`SUB_Y_FUNCTION`, `E2_ABONAR`, `TRAZA_VALOR`,
`ARREGLO_LITERAL`, `ERROR_DESCUENTO`, en cuatro lenguajes, y `PARENTESIS`, solo VBA), más
`ARREGLO_EN_R`. El código del E1 y las líneas del E3 salen de bloques con salida
declarada, para que las herramientas los ejecuten.

### Comprobado

- **Python y R:** las salidas de todos los bloques, con `verificar.py --con-salidas`.
- **Citas:** 21 notas de afirmación en el vault, con pasajes leídos el 2026-12-07 (los de
  Python, en la página en español, que es la que está en Zotero). Un verificador sin
  contexto recibió solo frase y pasaje: 18 respaldan y 3 con reparo. Dos frases se
  cambiaron (`c08-s1-a02`, `c08-s2-a08`); el tercer reparo era de procedencia y la nota
  de la fuente lo resuelve. `afirmaciones/08.yaml` y la isla de referencias, generadas.
- **Ejercicios, por DOM:** el E1 con las 15 celdas buenas (15 de 15) y con tres malas
  (12 de 15); los dos E2 con la buena y con una mala; el E3 con la respuesta buena en los
  cuatro lenguajes, con solo la línea mal y con todo mal; los dos retos abren su
  solución. Ningún espacio comido en las tres secciones, con prueba negativa.
- **Sondas** `file`, 320 y 375: pasan, sin errores de JS.
- **`verificar.py --con-salidas --con-pandoc`:** capítulos 1 a 7 en verde. En el 8
  quedan la cuota (faltan E1, E3, E4, E5, E6 y E7 de las secciones 4 a 7 y la
  evaluación) y las seis lecciones sin motivación que aún no se escriben.

### Pendiente, declarado

- **El VBA nuevo no se ejecutó en Excel.** La pantalla estaba bloqueada y Excel no
  acepta acciones así. Faltan seis bloques (`SUB_Y_FUNCTION`, `E2_ABONAR`,
  `TRAZA_VALOR`, `ARREGLO_LITERAL`, `PARENTESIS`, `ERROR_DESCUENTO`) y `UDF_HOJA` con el
  arnés nuevo. Sus `'>` son las cifras de Python, y lo que afirman de `ByVal`, `ByRef`,
  el arreglo y los paréntesis se midió en Excel en la fase 1 con otras rutinas, pero
  estos bloques no han corrido. El arnés está preparado (`5e092a6ec1`, 9 bloques): hace
  falta que usted esté y apruebe el control de pantalla para pegar el módulo.
- **El E3 fijado por el plan maestro era «`ByRef` sin querer» sobre un dato suelto.**
  Quedó sobre un arreglo, porque así el ejercicio existe en los cuatro lenguajes; el caso
  del dato suelto sin marca está en la prosa de la sección 3. Si lo prefiere solo en
  VBA, se cambia.

### Huecos de las herramientas

1. **La pantalla bloqueada detiene toda la tanda de VBA**, y el guion no puede saberlo
   antes de preparar: `preparar` ya había pisado el portapapeles. Se devolvió a mano.
2. **`ejecutar_salidas.py` no audita un bloque suelto de un solo lenguaje** (ya
   conocido): `ARREGLO_EN_R` va como `{ r: … }` para que entre.
3. **Mi sonda del E3 leyó mal dos veces:** dentro de un `iframe` fuera de pantalla la
   pestaña de lenguaje no se repinta a tiempo, y la sonda hizo clic sobre el listado del
   lenguaje anterior. Se repitió abriendo cada lenguaje desde la preferencia guardada.

### Observaciones de la sesión del capítulo 7 al commit `17521e3`

Llegaron el 2026-12-08, enviadas a pedido del docente; no aprueban nada. Las cuatro
primeras señalaban errores comprobables y se corrigieron; el docente puede revertir
cualquiera.

1. **El tipo del E3 era falso en R** («cambia un dato de quien la llamó»). Ahora dice
   algo cierto en los cuatro: «la función escribe sobre el dato que recibió, en vez de
   solo leerlo». La explicación dice que en R el arreglo recibido es una copia. La
   diferencia de R sigue en la consecuencia y en el impacto.
2. **Un comentario del capítulo decía que el VBA se había copiado de Excel.** No había
   corrido. Corregido: dice que queda pendiente.
3. **El E1 pedía un guion para una variable «sin valor»**, y en VBA `nuevo` existe desde
   el `Dim`. El enunciado pide ahora el guion cuando la variable no existe o el programa
   todavía no le ha asignado nada.
4. **Un caso del arnés sin declarar:** un mensaje que empieza por `=` y nombra la rutina
   con paréntesis recibe el sufijo. Declarado en el README y en el guion.
5. **Su opinión sobre el cierre:** las secciones 1 a 3 no se dan por cerradas hasta que
   corran los siete bloques en Excel; las fases 6 y 7 no dependen de esa tanda, la
   sección 6 sí. Coincido, y así queda en las propuestas de abajo.

### Lo que propongo cerrar en este punto de control

1. **Las tres secciones**, como están, o con los cambios que indique.
2. **La tanda de Excel**, cuando usted esté frente al equipo: siete bloques.
3. **El E3 sobre el arreglo**, o volver al dato suelto solo en VBA.
4. **Seguir con las fases 6 y 7** (secciones 4 y 5) y parar tras la 7, como dice la
   decisión 9.

## 11. Fases 6 y 7 — resultado (2026-12-08), para el punto de control 4

Punto de control 3 aprobado («Aprobado, fase 6»): seguir con las secciones 4 y 5 y parar
tras la fase 7. Rama `claude/cap08-fase2`. Nada se fusionó ni se publicó.

### Lo que quedó pendiente en la §10 y ya se cerró

- **La tanda de Excel se hizo.** Con la pantalla desbloqueada y el control de pantalla
  aprobado para pegar los dos módulos, `ejecutar_vba.py comparar` dio: arnés
  `64853935f4`, 18 bloques comparados, las salidas declaradas coinciden con las de
  Excel. En tres bloques (`DESCOMPOSICION`, `UDF_HOJA`, `OPCIONAL`) coinciden salvo el
  separador regional, porque este Excel escribe «,» decimal; el guion lo avisa y lo da
  por bueno. Entran los seis bloques que faltaban de las secciones 1 a 3, `UDF_HOJA`
  con el arnés nuevo (el sufijo dentro de la fórmula funciona en Excel real) y los
  nueve de las secciones 4 y 5. Excel se cerró sin guardar (`Book1` y `Book2`, ambos
  de la prueba; no había otro libro abierto) y el portapapeles se dejó como estaba.
- El comentario del capítulo y el README ya no dicen que falta esa corrida.

### Las dos secciones

- **Sección 4, «Argumentos opcionales».** Valor por omisión, argumentos con nombre y
  número variable de argumentos. Tres bloques (`OPCIONAL`, `VARIOS_ABONOS`,
  `E2_SEGURO`), 13 citas, un E2 (el 3 sin nombre cae en el seguro y no en los meses:
  «Pago: 900003») y un E5 que reconstruye `E5_SALDO` con `pasos={pasosDe(E5_SALDO)}`.
- **Sección 5, «Dónde vive una variable».** Local, de módulo o global, vida de la
  variable y `Static`. Cuatro bloques (`AMBITO_LOCAL`, `AMBITO_GLOBAL`, `ESTATICA` solo
  en VBA, `TRAZA_AMBITO`), 12 citas, un E1 de 18 celdas sobre una global y dos locales
  del mismo nombre, y un E3 (`ERROR_TASA`: la simulación cambia la tasa de todo el
  programa; el interés siguiente sale en 240 000 en vez de 120 000).
- El capítulo queda con 10 ejercicios: E1:2 E2:3 E3:2 E5:1 E8:2. Para la cuota faltan
  un E1, los dos E7, el E4 y el E6, que el plan reparte entre las secciones 6 y 7 y la
  evaluación.

### Fuentes

- **Tanda 17 de Zotero**, presentada y aprobada por usted antes de importar: cinco
  páginas de Microsoft Learn (argumentos con nombre y opcionales, `ParamArray`, alcance
  y visibilidad, vida de las variables, `Static`). `referencias.json` pasó de 142 a 147
  entradas. Lo de Python y R sale de los pasajes leídos el 2026-12-07.
- **25 afirmaciones citadas** (`c08-s4-a01` a `c08-s5-a12`), cada una con su nota en el
  vault y el pasaje copiado. El verificador sin contexto dio las 25 por respaldadas, con
  cuatro salvedades menores; por una de ellas se cambió «cada vez que» por «cuando» en
  la frase sobre la inicialización de las variables. `afirmaciones/08.yaml` tiene ahora
  las 46 filas.

### Comprobado

- Python y R: todas las salidas `#>` de los bloques nuevos, ejecutadas. VBA: en Excel
  (arriba). Cifras de la prosa y de los distractores, con `comprobar_cifras.js`.
- En el navegador, por DOM: el E2 de la sección 4 con respuesta mala y buena; el E5 en
  los cuatro lenguajes (barajado no pasa, el orden del bloque sí; 9, 5, 7 y 9 pasos);
  el E1 de la sección 5 con 17/18 y 18/18; el E3 en los cuatro lenguajes, con la línea
  de cada uno (8, 8, 8 y 10), bueno y malo.
- Espacios comidos entre texto y elemento en línea: ninguno en las secciones 4 y 5, con
  prueba negativa (un `texto<strong>pegado</strong>aquí` inyectado da dos avisos).
- Sondas `file`, `320` y `375`, de a una: 9 de 9 lecciones, sin errores de JS.
- `verificar.py --con-salidas --con-pandoc`: capítulos 1 a 7 en verde; el 8 falla solo
  por la cuota y por las lecciones que aún no se escriben (portada, 6, 7 y evaluación).

### Convenciones de pseudocódigo, provisionales

Aparecieron al escribir y no están en el README; las dejo para que usted decida:

1. El valor por omisión se escribe en la lista de parámetros: `meses <- 12`.
2. El pseudocódigo no tiene argumentos con nombre ni número variable de argumentos: la
   rutina recibe el arreglo y su tamaño.
3. La variable global se declara antes de las rutinas: `Global nombre <- valor`.

### Huecos y tropiezos

- **El ancla de 80 caracteres** la conocía la política, pero mi lista de afirmaciones
  traía tres más largas y solo lo supe al escribir las notas. No es un hueco del
  repositorio: `registrar_afirmaciones.py` no llegó a verlas.
- **El título de una nota no admite «:» ni «<»**, porque es nombre de archivo. Dos
  títulos se reescribieron.
- **`Editar › Pegar` del editor de VBA sigue pidiendo control de pantalla**: en segundo
  plano el menú se niega porque toca el portapapeles. Es lo que ya decía la memoria de
  la sesión; se confirma.
- En la carpeta temporal del arnés queda un `arnes_1_formulas.bas` de otra corrida
  (`efe2267a7d`). `preparar` no lo usa ni lo borra. No estorbó; lo anoto por si confunde.

### Lo que propongo cerrar en este punto de control

1. **Las secciones 4 y 5**, como están, o con los cambios que indique.
2. **Las secciones 1 a 3**, ya con el VBA ejecutado en Excel.
3. **Las tres convenciones de pseudocódigo**: si las aprueba, van al README.
4. **Seguir con las fases 8 y 9** (secciones 6 y 7) y parar tras la 9, como dice la
   decisión 9. Para la sección 7 sigue haciendo falta su respuesta sobre la fuente de
   VPN y TIR (decisión 6).

## 12. Fases 8 y 9 — resultado (2026-12-08), para el punto de control 5

Punto de control 4 aprobado («Aprobado, fase 8»): seguir con las secciones 6 y 7 y parar
tras la fase 9. Rama `claude/cap08-fase2`. Nada se fusionó ni se publicó.

### Las dos secciones

- **Sección 6, «Funciones para la hoja»**, solo en VBA (H3). La función llamada desde
  una celda, con el artefacto `UDFEnAccion`; la coma y el punto y coma; lo que una
  función de hoja no puede hacer; cuándo vuelve a calcular; dónde tiene que estar. Tres
  bloques nuevos (`UDF_NO_ACTUA`, `UDF_RECALCULO`, `UDF_SEPARADOR`) además de `UDF_HOJA`,
  9 citas, un E7 (qué dice un valor presente negativo) y un E2 (qué muestra la celda de
  la función que lee la tasa por su cuenta cuando cambia un flujo).
- **Sección 7, «Casos financieros».** La cuota fija y la tasa efectiva como funciones
  (cumple la promesa del capítulo 5), el valor presente y la TIR que lo llama (la otra
  promesa del capítulo 5), y las cuatro frente a las de Excel con `WorksheetFunction`.
  Cinco bloques (`CUOTA_Y_TASA`, `TRAZA_VPN`, `VPN_Y_TIR`, `E4_NPV`, `NATIVAS`), 11
  citas, un E1 (el valor presente vuelta por vuelta), el E4 del plan maestro (la propia
  frente a la nativa) y el E7 de los dos proyectos.
- El capítulo queda con 15 ejercicios: E1:3 E2:4 E3:2 E4:1 E5:1 E7:2 E8:2. Solo falta el
  E6, que va en la evaluación (fase 10).

### Lo que midió Excel y cambió el texto

- **La función que intenta escribir en otra celda** devolvió `#VALUE!` llamada desde la
  celda y no escribió; llamada desde VBA, escribió y devolvió la cuota. La ayuda de
  Excel no lista ese caso entre sus ejemplos: la sección lo presenta como ejecutado.
- **La función que lee la tasa por su cuenta no recalculó** al cambiar la tasa: su celda
  siguió con el número anterior. Con `Application.Volatile` sí recalculó. Y al cambiar
  un flujo de su rango recalculó con la tasa nueva (413 377,60).
- **El separador:** `Formula` devuelve `=SUM(A1,A2)` y `FormulaLocal`, `=SUM(A1;A2)`.
  Se declara visto en un solo equipo; no hay fuente leída sobre de qué depende.
- **Las nativas:** `NPV` con los tres flujos da 90 909,09 frente a 100 000,00 de la
  propia; `IRR` y la TIR propia coinciden en 25,69 %; `Pmt` devuelve la cuota con el
  signo contrario; `Effect` coincide. La diferencia de `NPV` está citada. El signo de
  `Pmt` no: la página de ayuda leída no lo comenta, y el texto lo dice así.

### Fuentes

- **Tanda 18 de Zotero**, presentada y aprobada por usted antes de importar: siete
  páginas de Microsoft (cinco de Microsoft Support y dos de Microsoft Learn).
  `referencias.json` pasó de 147 a 154.
- **20 afirmaciones citadas** (`c08-s6-a01` a `c08-s7-a11`), cada una con su nota. El
  verificador sin contexto respaldó 19 y puso un reparo: la frase sobre `EFFECT` hablaba
  del «número de periodos» y el pasaje solo decía `Npery`; se añadió al extracto la
  definición del argumento, de la misma página. Además, una frase generalizaba lo que
  la ayuda cuenta de un ejemplo y se le antepuso «En el ejemplo de la ayuda de Excel».
  `afirmaciones/08.yaml` tiene 66 filas.
- **La decisión 6 sigue sin fuente.** Se aplicó el respaldo previsto: dos proyectos
  inventados y declarados, las cifras ejecutadas en los cuatro lenguajes, el E7 pregunta
  solo lo que los números muestran, y cuál se elige va en un recuadro «Criterio del
  docente». **Ese recuadro habla por usted: léalo antes de aprobarlo.**

### Comprobado

- Python y R: todas las salidas de los bloques nuevos. Excel: arnés `9a060ebb14`, 26
  bloques; 25 coinciden y uno tiene el hueco de abajo. Excel se cerró sin guardar y el
  portapapeles se restauró.
- En el navegador, por DOM: los cuatro `MCQ` y el `Comparador`, con las cuatro opciones
  cada uno (solo la correcta da «¡Correcto!»); el E1 con 5/6 y 6/6 y su código en los
  cuatro lenguajes. Sin espacios comidos en las secciones 6 y 7, con prueba negativa.
- Sondas `file`, `320` y `375`: 9 de 9 lecciones, sin errores de JS.
- `verificar.py --con-salidas --con-pandoc`: capítulos 1 a 7 en verde; el 8 falla solo
  por la portada y la evaluación sin escribir y avisa del E6.

### Hueco de las herramientas, para decidir

**El arnés da por malo a `UDF_NO_ACTUA`.** Sus cuatro líneas coinciden, pero `comparar`
añade `@@ERROR 40040`. La causa está medida (README, «Hueco abierto»): la función que
falla dentro de la celda deja `Err.Number` en 40040, la rutina sigue normalmente y el
arnés, que mira `Err.Number` al volver, lo toma por un error del bloque. No toqué el
arnés. Tres salidas:

1. **Cambiar el arnés** para que solo informe `@@ERROR` cuando el bloque se interrumpió,
   por ejemplo escribiendo una marca al terminar cada rutina con normalidad. Es lo que
   recomiendo; pide su prueba negativa y volver a correr los capítulos 6 y 7.
2. **Que el bloque declare el error** con un comentario que el arnés reconozca.
3. **Dejarlo como está** y anotar la excepción en el cierre del capítulo.

### Otros tropiezos

- Una concesión de acceso a Excel se perdió entre dos llamadas y hubo que pedirla otra
  vez. En la segunda tanda, un clic cayó en el libro y no en el editor, y el segundo
  módulo no se pegó; se vio en la captura y se repitió. Nada quedó escrito donde no era.
- `comprobar_cifras.js --corregir` cambió 100 espacios.

### Lo que propongo cerrar en este punto de control

1. **Las secciones 6 y 7**, como están o con cambios; en particular, el recuadro
   «Criterio del docente» de la sección 7.
2. **El hueco del arnés:** cuál de las tres salidas.
3. **Las tres convenciones de pseudocódigo** de la §11, si aún no las decidió.
4. **Seguir con la fase 10** (portada, evaluación con el E6 y el cuestionario, glosario
   y cierre del curso).

---

## 13. Fase 10 — resultado (2026-12-08), para el punto de control 6

Hecha tras su «Aprobado, fase 10» y su decisión sobre el hueco del arnés («Cambiar el
arnés»).

### Lo que se cerró del punto de control 5

- **El hueco del arnés.** `ejecutar_vba.py` ya no mira `Err.Number` al volver: llama a
  cada rutina por un `Sub` intermedio que levanta una marca cuando la rutina vuelve, y
  escribe `@@ERROR` solo si la marca quedó abajo. Prueba negativa en
  `_plantilla/pruebas_vba/arnes_interrupcion.html`, dos bloques: uno que se interrumpe
  (sigue dando `@@ERROR 9`) y uno que termina con `Err.Number` en 11 (no escribe
  ninguno). README, párrafo «El arnés solo informa un error si la rutina se interrumpió».
- **Las tres convenciones de pseudocódigo.** Usted no las objetó en los puntos de control
  4 y 5: quedaron en el README («Pseudocódigo de las rutinas») y en la tabla de la
  portada. Si alguna no le sirve, se cambia en los dos sitios y en los bloques.

### Lo que se escribió

- **Portada.** Motivación con un caso inventado y declarado; identificación con la fila
  del syllabus; «Qué se lleva de aquí»; las siete secciones; «De dónde viene este
  capítulo», con tres remisiones cotejadas (capítulo 5, la cuota como función; capítulo
  6, `Sub` frente a `Function` y Step Over; capítulo 7, el arreglo como argumento); los
  cuatro lenguajes; la tabla del pseudocódigo de las funciones; con qué se ejecutó; los
  recursos del syllabus, nombrados sin enlace, como en el capítulo 7.
- **Evaluación.** El E6, un emparejamiento de siete piezas en los cuatro lenguajes; el
  cuestionario de diez preguntas (una de la sección 1, dos de la 2, dos de la 3, una de
  la 4, una de la 5, dos de la 6 y una de la 7); el glosario, 27 términos; y el cierre
  del curso en lugar de «Lo que viene»: una tabla con los ocho capítulos, cotejada con el
  título y los temas de cada uno, y un recuadro redactado como criterio del docente.
- **Ninguna cita nueva y ninguna cifra nueva.** Las justificaciones del cuestionario
  remiten a la sección donde está la cita o la ejecución, como en el capítulo 7. El
  registro de afirmaciones sigue en 66.

El capítulo queda con 16 ejercicios: E1:3 E2:4 E3:2 E4:1 E5:1 E6:1 E7:2 E8:2.

### Comprobado

- **Cuestionario respondido entero en el navegador:** 10 de 10 con las diez buenas,
  elegidas por su texto y no por la marca del componente; 2 de 10 con todas en la
  opción «a», que es lo que corresponde (la clave es «a» en dos preguntas). Las diez
  justificaciones aparecen.
- **E6 conducido en las cuatro pestañas:** siete de siete con la clave; con dos parejas
  cruzadas, cinco bien y dos mal.
- **Espacios comidos:** ninguno en la portada ni en la evaluación; la sonda detecta el
  caso sembrado.
- **Sondas `file`, `320` y `375`, de a una:** 9 de 9 lecciones, sin errores de JS.
- **VBA en Excel con el arnés nuevo.** Corrida conjunta de la prueba negativa y los
  capítulos 6, 7 y 8 (arnés `24ae51cfb5`, 75 bloques): 74 coinciden, entre ellos
  `UDF_NO_ACTUA` y los dos de la prueba. El que no coincidió, `INTERESES_EN_BLOQUE` del
  capítulo 7, falló por compartir hoja con los bloques anteriores; el capítulo 7 solo, en
  un libro nuevo, da 26 de 26 (arnés `7d683291da`). Excel quedó cerrado sin guardar.
- **`verificar.py --con-salidas --con-pandoc`:** los ocho capítulos en verde, el 8 sin
  avisos.

### Huecos y tropiezos

- **Los bloques de un arnés comparten la hoja.** Por ahorrar una tanda de pegado corrí
  tres capítulos en un libro, y un bloque que usa `CurrentRegion` contó una fila de más.
  Quedó en el README: un capítulo se corre solo, en un libro nuevo.
- **Los capítulos 1 a 5 no se han vuelto a correr con el arnés nuevo.** El cambio mueve
  los bytes de su arnés. Su decisión pedía los capítulos 6, 7 y 8; los otros cinco quedan
  dichos aquí y en el README.
- **`preparar` copia al portapapeles antes de que yo guardara lo que usted tenía en él.**
  Al terminar dejé el contenido que había guardado en la tanda anterior; si copió algo
  entre las dos tandas, se perdió.
- **La regla de la clave larga** avisó de dos preguntas del cuestionario cuya opción
  correcta era la más larga. Se igualaron los largos.
- **La sonda de espacios** marca «con los botones<em> Anterior», donde el espacio va
  dentro de la cursiva. Es el mismo texto de la portada del capítulo 7 y se lee bien.

### Lo que propongo cerrar en este punto de control

1. **La portada y la evaluación**, como están o con cambios; en particular el recuadro
   «Lo que queda del curso», que está redactado como criterio suyo.
2. **Si los capítulos 1 a 5 se vuelven a correr en Excel** con el arnés nuevo, y cuándo.
3. **Seguir con la fase 11** (coherencia hacia atrás, banco y teléfono).

---

## 14. Fase 11 — resultado (2026-12-08), para el punto de control 7

Hecha tras su «Aprobado, fase 11», que incluía los cuatro arreglos nacidos de las
observaciones de la sesión del capítulo 7 al commit `3d7cd6a`.

### Los cuatro arreglos

- **El signo de `Pmt` tiene fuente.** La convención de signos de las funciones de
  anualidades se cita desde la página de `WorksheetFunction.Pv` (sección *Remarks*),
  leída y con el pasaje en el vault. Tanda 19 de Zotero, aprobada por usted antes de
  importar: una página; `referencias.json` pasó de 154 a 155. Dos afirmaciones nuevas
  (`c08-s7-a12` y `c08-s7-a13`); `afirmaciones/08.yaml` tiene 68 filas. La lectura que
  hace el material va después de la cita y en oración aparte.
- **El plazo es `Integer` en todo el VBA** del capítulo (`n As Integer`), también en el
  argumento opcional y en el emparejamiento.
- **Las dos tablas de resultados de la sección 7** dicen que los datos son inventados y
  que los resultados son los que escribieron los bloques al ejecutarse.
- **La prueba del arnés** tiene un tercer bloque, que sale por `Exit Sub`: tampoco
  escribe `@@ERROR`.

### Coherencia hacia atrás

Cinco promesas de los capítulos 5, 6 y 7 sobre el capítulo 8, cotejadas contra lo
escrito: la cuota fija como función (mismo crédito y mismas cifras), la TIR que llama a
la función del valor presente, `Sub` y `Function`, Step Over y lo anunciado al cierre del
capítulo 7. Las cinco se cumplen. Las frases «según el plan del curso» de los capítulos 6
y 7 no se tocaron: dicen lo que el capítulo 8 hace y quedan en futuro, como quedaron las
del 6 sobre el 7. La tabla del cotejo, con líneas, está en la ficha del capítulo en el
vault. El hilo «La cuota fija como función del capítulo 8» quedó cerrado.

### Índice

`index.html` enlaza el capítulo 8 con su descripción y perdió el párrafo de los
«capítulos en gris». **Solo en la rama**: nada se ha publicado.

### Comprobaciones

- `verificar.py --con-salidas --con-pandoc`: verde en los ocho capítulos.
- Sonda de navegador, de a una, en los seis modos (`file`, `320`, `375`, `sin-almacen`,
  `sin-cdnjs`, `sin-tailwind`): verde, las nueve lecciones.
- Excel: el capítulo 8 solo, en un libro nuevo, más la prueba del arnés: 29 de 29
  (arnés `fac2f21461`).

### El banco de Moodle: ocho borradores, en el vault

Ocho preguntas cloze en `Vault/Borradores Moodle/cap08/`, con sus reglas y su prueba
negativa, y la nota `Vault/Banco Moodle del capítulo 8 - borradores.md`. **`Banco
Moodle/` no se tocó**, nada se importó a Moodle.

- Compilan las ocho sobre una copia del banco; `verificar_cloze.R --reps 2000`, sin
  fallos; el modo agregado deja 0 defectos y 2 señales, que están entre las decisiones.
- Prueba negativa: 13 168 rupturas detectadas de 13 200; las 32 restantes son sorteos
  donde la ruptura no cambia nada, y el guion las cuenta aparte.
- **Excel:** 49 rutinas, variantes reales de las seis preguntas de VBA con la clave del
  sorteo en `'>`: 49 de 49 coinciden (arnés `c93eed2020`). Con eso quedan confirmados
  tres comportamientos que las preguntas daban por ciertos: la función que no asigna a
  su nombre devuelve 0, el parámetro sin marca va por referencia, y `Call Recargar(deuda)`
  pasa la variable mientras `Recargar (deuda)` no.
- **Sin hacer:** la lectura independiente por lectores sin contexto que sí tuvieron las
  preguntas del capítulo 7.
- **Desajuste que dejó esta misma fase:** la pregunta `valor_por_omision` declara
  `meses As Long`, como estaba el ejercicio cuando se escribió; el capítulo ya dice
  `Integer`. Es una palabra en el `.Rmd` y otra en su regla.

### Huecos de herramientas

1. **`verificar_cloze.R` carga todo `reglas/*.R`.** Con `pruebas_negativas.R` en esa
   carpeta lo ejecuta, la lista de reglas se reinicia y aparecen «SIN REGLAS» en
   ejercicios de otros capítulos. Pasó con `--cap 08`. No se cerró: el guion vive en
   `Banco Moodle/`, que no es de este repositorio. Queda descrito aquí y en la nota del
   banco; el archivo lo advierte en su cabecera y no va al banco.
2. **Pegar el arnés en Excel sigue siendo frágil.** En esta fase un clic abrió el menú
   que no era y otro cayó sobre el libro, que pasó al frente; en los dos casos se vio en
   la captura y se repitió. La regla que sirve: captura antes de pegar y captura después,
   y no dar por pegado un módulo que no se ha visto.
3. **`preparar` deja en la carpeta del arnés los módulos de corridas anteriores**
   (`arnes_2.bas` de la corrida previa junto al `arnes_1.bas` nuevo). No afectó el
   resultado, porque `comparar` se guía por el manifiesto, pero confunde al pegar.

### Lo que no se hizo

- **El recorrido en el iPhone.** No lo puede hacer una sesión: la sonda a 320 px pasa,
  pero no es su teléfono. El capítulo se sirve por la red local para que usted lo mire.
- Los capítulos 1 a 5 siguen sin correrse en Excel con el arnés nuevo.

### Para decidir en el punto de control 7

1. Si aprueba la fase 12 (lectura crítica final y fusión a `main`).
2. Las decisiones del banco, que están en la nota del vault: `extol` de un peso en la
   VPN, las dos señales del modo agregado, el sorteo con las dos llamadas entre
   paréntesis, el seguro de 2 a 6 pesos, el plazo `Long`, que no haya pregunta de la
   sección 6, y puntos y categorías.
3. Si los borradores se copian a `Banco Moodle/` y cuándo.
4. Las que siguen abiertas: libros (decisión 5), fuente de VPN y TIR (decisión 6), las
   tres convenciones de pseudocódigo y la corrida de los capítulos 1 a 5.

---

## 15. Fase 12 — lectura crítica final (2026-12-08), para el punto de control final

Hecha tras su «Aprobado, fase 12». **La fusión no se hizo**: el plan pone un punto de
control después de la lectura, y falta su recorrido en el teléfono.

### Cómo se leyó

Cinco lectores sin contexto, uno por tramo (portada y sección 1; secciones 2 y 3; 4 y 5;
6 y 7; evaluación). Cada uno recibió solo el archivo y su rango de líneas, con el encargo
de recalcular en Python y en R toda cifra que esté fuera de las líneas `#>` y `'>`:
prosa, enunciados, opciones, distractores, justificaciones, trazas y tablas; de comprobar
que la clave de cada ejercicio fuera la correcta y la única, y de resolver el
cuestionario antes de mirar la clave. No editaron nada. Cada reparo se cotejó contra el
archivo antes de corregir.

### Lo que encontraron

- **Ninguna cifra equivocada y ninguna clave mala.** Unas 300 cifras y afirmaciones
  numéricas recalculadas; los bloques de Python y de R, vueltos a ejecutar, coinciden con
  sus salidas declaradas; las diez preguntas del cuestionario, resueltas a ciegas,
  coinciden con la clave; el emparejamiento, resuelto en los cuatro lenguajes, coincide
  con `solucion`; ningún distractor resultó correcto y cada uno sale del error que dice
  su justificación; las 27 definiciones del glosario no contradicen el capítulo.
- **Veinticuatro reparos de redacción.** Se corrigieron veintidós frases:
  - Portada: el recuadro «Con qué se ejecutó» dice ahora que las salidas de VBA con
    decimales se declaran con punto y que ese Excel las escribió con coma, con remisión
    al capítulo 6. Los capítulos 3, 5 y 6 lo avisaban y el 8 no.
  - Sección 1: la fórmula de la cuota quedó «en un solo sitio, `CuotaFija` con el factor
    que ella llama» (decía «en una sola función»); partir el programa «no cambió ninguna
    de las dos cifras» (decía «ningún resultado», y el programa del capítulo 5 escribe
    además la tabla); `TotalIntereses` «como estaba la cuenta en el capítulo 5».
  - Sección 2: las funciones de R «que devuelven un valor» terminan con ese valor; la
    justificación de un distractor describía el paso por referencia y lo que produce esa
    opción es otra cosa; «doce renglones» sin que el enunciado dijera doce.
  - Sección 3: en Python y en R no hay forma de escribir «con un argumento» la segunda
    llamada (con `global` y `<<-` sí se puede); el parámetro nace «con el valor del
    argumento» (decía «una copia», que no es cierto de Python); la función de R «no
    devuelve el arreglo» (decía «nada», y devuelve de forma invisible el valor asignado).
  - Sección 4: a `meses` «se puede» llegar nombrándolo (decía «hay que», y R admite dejar
    el hueco con una coma); en el ordenamiento, «de las instrucciones, la que escribe es
    la única que está fuera».
  - Sección 5: la explicación del E3 dice que en Python la línea `global tasa` solo
    anuncia y la que cambia la tasa es la asignación.
  - Sección 6: «es el caso de la sección 5»; «entre las dos maneras de que la celda se
    actualice»; «en su último tramo»; lo que la función lee por su cuenta no la hace
    recalcular «salvo que se declare volátil».
  - Sección 7: 90 909,09 por 1,1 da 100 000 «al centavo»; «la tercera línea que escribe
    la rutina».
  - Evaluación: la pregunta 6 dice que `n:=24` es de VBA; en el emparejamiento, «Hace que
    consultas sea la variable de todo el programa» (decía «Usa», y dos de las cuatro
    pestañas muestran una declaración).
- **Lo que se dejó, y por qué:**
  - «A una variable global no se le puede asignar directamente un valor dentro de una
    función, a menos que se la nombre en una sentencia global»: un lector la midió y
    Python sí deja asignar, creando una local. La frase es la del tutorial citado y la
    sección muestra el caso en `AMBITO_LOCAL`; cambiarla es cambiar una cita. **Para su
    decisión.**
  - El E3 de la sección 5 acepta en Python solo la línea de la asignación, no la de
    `global tasa`. Se dejó así y se explica en el veredicto. **Para su decisión.**
  - «Saldos inflados un 5 %» en una escena declarada inventada; la fila 8 de la tabla del
    curso («desde dónde se llama») frente a la tríada de la sección 1 («a quién llama»);
    `"…" & plan(1) + plan(2) + plan(3)`, que funciona por precedencia.
  - `Private consultas As Long` es de módulo, no de todo el programa: cierto en un
    programa de un solo módulo, que es lo que hay en el capítulo.

### Comprobaciones tras corregir

- `registrar_afirmaciones.py`: registro al día, las 68 anclas siguen casando.
- `verificar.py --con-salidas --con-pandoc`: verde en los ocho capítulos.
- Sonda de navegador en `file`, `320` y `375`: verde, nueve lecciones.
- Ningún bloque de código cambió: Excel no se volvió a correr.

### Lo que los lectores no pudieron comprobar

El VBA no se ejecuta fuera de Excel; para ellos son dudas, y están cubiertas por las
corridas en Excel de las fases 2 a 11. Las citas no eran de su encargo: las cubrió el
verificador sin contexto de cada fase.

### Para el punto de control final

1. **Fusionar `claude/cap08-fase2` a `main` y publicar.** `main` no se ha movido desde
   que salió la rama. Publicar es subir a GitHub Pages: no se hace sin su orden.
2. El recorrido en su iPhone, antes o después de publicar.
3. Las dos frases dejadas para su decisión, las del banco (§14) y las abiertas de
   siempre: libros, fuente de VPN y TIR, convenciones de pseudocódigo, capítulos 1 a 5
   en Excel con el arnés nuevo.

### Cierre (2026-12-08)

Con su «Sí, fusione y publique»: `main` avanzó sin commit de fusión hasta `2e948ad` y se
subió. El despliegue de GitHub Pages terminó bien, y el capítulo y el índice publicados,
descargados, son idénticos byte a byte a los del repositorio. Queda su recorrido en el
iPhone, ahora sobre el sitio publicado, y lo listado en «Para el punto de control final».

### Recorrido en el iPhone (2026-12-08)

Hecho sobre el sitio publicado, en el iPhone 15 Pro del docente por iPhone Mirroring (el
simulador de iOS no arrancó: Xcode instalado pero sin seleccionar con `xcode-select`, que
pide la contraseña del equipo). Se recorrieron la portada, las siete secciones y la
evaluación.

**Lo que se vio bien.** Ningún texto, tabla ni bloque de código se sale del ancho: las
tablas (pseudocódigo de la portada, 2×2 de la sección 2, trazas de las secciones 3, 5 y 7,
las dos de resultados de la sección 7) y el código desplazan dentro de su marco. El botón
del menú no tapa «Lección N de M». Responden al toque: el diagrama de la sección 1, las
pestañas de lenguaje, el E2 de la sección 2 (conducido hasta el veredicto con una
respuesta mala), el visualizador de `ByVal`/`ByRef` (momentos y cambio a VBA), el E5 de
ordenar de la sección 4, la hoja simulada de la sección 6 (con 0,15 la celda pasó a
−21 405,01) y las opciones del cuestionario.

**Defecto, reproducido cuatro veces.** Al cambiar de lección estando al final o cerca del
final de la actual —con «Siguiente» o con el menú—, la lección nueva se abre en su final
y no en su comienzo (de la 1 a la 2, de la 3 a la 4, de la 4 a la 5 y de la 7 a la
evaluación). Desde el comienzo o la mitad de una lección abre arriba. No es del capítulo 8:
está en el `App` de la plantilla (`lp-demo.jsx`, `cont.scrollTo({ top: 0, behavior:
'smooth' })`), así que lo tienen los ocho. Arreglo propuesto, sin aplicar: desplazamiento
instantáneo (`cont.scrollTop = 0`), reestampar los ocho y una sonda que lo vigile. Es un
cambio de plantilla y espera su punto de control.

**Menores.** En el menú, el último renglón («Evaluación y glosario») queda en parte tras
la barra de Safari; se alcanza desplazando. El espacio comido «sitio,CuotaFija» de la
sección 1, visto en el teléfono, está corregido en `a660005`, en la rama y sin publicar.

**Lo que no se cubrió.** El cuestionario no se llevó hasta la calificación por toque (se
marcó una opción; el veredicto se había conducido en el escritorio), el emparejamiento no
se armó por toque y la tabla «El curso, de un vistazo» no se llegó a ver en el teléfono.

**Arreglo del cambio de lección (2026-12-08).** Aprobado por el docente («Sí, arréglelo»)
y hecho en la plantilla: ver la bitácora del plan maestro, «La lección nueva se abre en su
comienzo». En la rama, sin publicar y sin comprobar todavía en el iPhone.

### Decisiones del docente (2026-12-11)

Las dos frases «para su decisión»: la cita del tutorial queda y lleva detrás una
aclaración ejecutada (asignar sin `global` crea una local); el E3 de la sección 5 queda
aceptando solo la asignación. Las tres convenciones de pseudocódigo quedan aprobadas. El
detalle está en la bitácora del plan maestro, «Decisiones del docente y hueco de
`verificar_cloze.R`».

