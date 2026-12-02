# Plan · Tarea 17 — Capítulo 7, «Arrays: unidimensionales y bidimensionales»

**Fecha:** 2026-12-01. **Estado:** aprobado por el docente el 2026-12-01 con la opción
recomendada en las diez decisiones (§3). Sigue sin respuesta suya un dato: si puede hacer
llegar el capítulo de arreglos de alguno de los cuatro libros impresos (decisión 5);
mientras tanto van a «Para profundizar».

**Archivo:** `Material html/07_LPF_Arrays.html`. **No existe.**

**Modelo:** `PLAN_TAREA16_CAPITULO_06.md`. Mismo método: cada sección se escribe una sola
vez, ya con sus citas, su código ejecutado y sus ejercicios probados.

---

## 0. Qué no se reabre

Zotero como autoridad, APA 7 generado, solo se cita lo leído, las seis clases de
afirmación, los ejercicios de interpretación E1–E8, la librería LP-CORE estampada, la
paleta institucional, el banco de Moodle solo en la carpeta del curso (su orden del
2026-12-01: no se sube a GitHub).

### Datos del syllabus, textuales

Fila «ARRAYS» de `Syllabus Logica de Programacion Financiera.xlsx`:

| Campo | Texto |
|---|---|
| Contenido | ARRAYS: uni, bidimensionales, codificación en VBA. |
| Estrategia | Cuestionario Moodle "Arreglos en VBA". |
| Horas | 12 horas |
| Evaluación | Cuestionario Moodle Arreglos (arrays) |
| Recurso | Videos «VBA Excel Matrices de una dimensión» y «Curso VBA Excel. Matrices de dos dimensiones I» (YouTube) |

Resultado de aprendizaje: RA2. El syllabus pone este contenido antes que el entorno de
VBA; el material lo invierte, y la portada del capítulo 6 ya lo declara.

### Lo que dice el plan maestro (§5, capítulo 7)

Siete secciones: (1) del escalar al arreglo, (2) unidimensionales: declaración, índices,
`Option Base`, `LBound`/`UBound`, (3) recorridos: `For` con índice y `For Each`,
acumular, (4) bidimensionales, «la hoja es una matriz», (5) dinámicos: `ReDim` y
`ReDim Preserve`, (6) leer un `Range` a un arreglo, (7) casos: flujo de caja como vector,
matriz de covarianzas, tabla de amortización como matriz. Tres artefactos:
`VisualizadorArray`, `MatrizPortafolio`, `IndicesInteractivo`. Nueve cloze de Moodle.

## 1. Estado medido (2026-12-01, `main` en `4ec7468`)

| Qué | Medida |
|---|---|
| Archivo del capítulo | no existe |
| `index.html` | el capítulo 7 figura como pendiente: «Arrays», 12 horas |
| Fuentes sobre arreglos en Zotero | **ninguna leída.** De 90 referencias, solo `Range.Value` toca el tema. No hay páginas de `Dim` con dimensiones, `ReDim`, `LBound`, `UBound`, `Option Base`, `For Each`, ni del error 9 |
| Libros generales del syllabus con capítulo de arreglos | Joyanes 2003, Cairó 2005, López Román 2003 y Oviedo 2005 figuran con acceso «impreso» y **solo metadatos**: nadie ha copiado un pasaje |
| Fuentes de finanzas (covarianza, portafolio, VPN) | ninguna en Zotero |
| Decisión D09 (índice de los arreglos en pseudocódigo) | abierta desde el 2026-11-10, con punto de control «capítulo 7» |
| Hilo «Los arreglos del capítulo 7» en el vault | abierto |
| Banco Moodle | no existe `rmd/cap07` |
| `ReDim`, `UBound`, `LBound`, `For Each`, `Option Base` en los capítulos 1 a 6 | cero apariciones |

## 2. Hallazgos

### H1 · El estudiante ya usó arreglos en cuatro capítulos, sin que nadie se los explicara

| Dónde | Qué usa |
|---|---|
| Cap. 1, ciclo de instrucción (3559–3616) | `memoria[0]`…`memoria[3]`; `Dim memoria(0 To 3) As Long`; lista de Python; `c(...)` de R con el aviso «en R los vectores empiezan en 1» |
| Cap. 1, comparador de la tasa (3661–3706) | `cuota[i]` de 1 a 12 en pseudocódigo, R y VBA, y de 0 a 11 en Python; `cuota` no se declara ni se llena |
| Cap. 2, búsqueda secuencial y binaria (4272–4466) | `cartera[i]` de 1 a 40 000; `Dim cartera(1 To 40000) As Long`; Python y R recorren con `for numero in cartera` |
| Cap. 5, TIR (7770) | `sum(cuota / (1 + medio) ^ (1:n))` en R, operación sobre un vector sin explicar |
| Cap. 6, sección 5 (5024–5045) | `Dim datos(1 To 5, 1 To 1) As Variant` y `Range("G2:G6").Value = datos` |

Como en el capítulo 6, este no presenta el tema desde cero: explica lo que ya se leyó.
Los ejemplos de las secciones 1 a 3 salen de esos bloques, con remisión.

### H2 · Las promesas hechas al capítulo 7 son contrato

| De dónde | Qué promete | Sección que la cumple |
|---|---|---|
| Cap. 1, 3849 | «Cada lenguaje numera las posiciones a su modo, y el curso lo explica más adelante» | 2 |
| Cap. 5, 6546–6551 | Guardar los resultados del simulador de plazos para compararlos u ordenarlos «pide un arreglo» | 1 y 3 |
| Cap. 6, 5265–5266 y 5946–5950 | «Guardar muchos valores en una sola variable» | 1 |
| Cap. 6, 6161–6165 | «Allí volverá la diferencia de tiempos entre ir a la hoja celda por celda y llevar un rango entero de una vez» | 6 |
| Cap. 6, 5248–5259 | `Value` devuelve un `Variant` con una matriz bidimensional | 4 y 6 |

«Ordenarlos» no está en ninguna sección del plan maestro. O se le da un lugar corto (el
mayor y el menor de un arreglo caben en la sección 3; ordenar de verdad es otro tema) o
se corrige la frase del capítulo 5. Es la decisión 7.

### H3 · El índice inicial ya es incoherente, y hay que decidirlo antes de escribir

`memoria` empieza en 0; `cartera` y `cuota`, en 1; Python siempre en 0; R siempre en 1;
VBA donde diga la declaración. Es la decisión D09, y es la primera que necesito.

### H4 · Los cuatro lenguajes vuelven a caber, salvo en la sección 6

Un arreglo existe en los cuatro. Pero no es lo mismo en cada uno: Python tiene listas
(y no arreglos de tamaño fijo), R tiene vectores y `matrix`, y `ReDim` no tiene
equivalente directo en ninguno de los dos, donde una lista o un vector crecen solos. La
sección 5 no se puede «traducir»: hay que decir qué hace cada lenguaje. La sección 6
(`Range` a arreglo) es solo de VBA, como la sección 5 del capítulo 6.

### H5 · No hay una sola fuente leída

Hay que leer e importar, a ojo, entre 12 y 16 páginas: de Microsoft, declaración de
arreglos, uso de arreglos, `Dim`, `ReDim`, `LBound`, `UBound`, `Option Base`,
`For Each…Next`, la función `Array`, `Erase`, el error 9 (subíndice fuera del
intervalo) y `Range.Resize`; del tutorial de Python, listas; de la documentación de R,
vectores, índices y `matrix`. Los cuatro libros impresos solo se citan si usted me hace
llegar las páginas del capítulo de arreglos (decisión 5).

### H6 · Los casos de la sección 7 hacen afirmaciones de finanzas sin fuente

Decir qué par de activos «diversifica mejor» a partir de una matriz de covarianzas es
una afirmación de teoría de portafolio. En Zotero no hay nada que la respalde. Lo que sí
cabe sin fuente: los datos inventados y declarados, y la lectura aritmética de la matriz
(qué celda es la de un par, por qué es simétrica, qué hay en la diagonal). La
interpretación financiera necesita una fuente suya o se redacta como criterio del
docente. Es la decisión 6.

### H7 · `VisualizadorArray` y el `Trazador`

El plan maestro dice que el visualizador «reutiliza el motor del `Trazador`». En el
capítulo 6 la misma promesa se midió antes de escribir. Aquí igual: en la fase 1 se mide
si el `Trazador` de LP-CORE sirve tal cual; si hay que tocar la librería, se propaga a
los seis capítulos publicados y se decide en el punto de control 1.

### H8 · La gráfica de tiempos ya existe

El capítulo 6 midió escribir y leer 100 000 valores celda por celda y en bloque. La
sección 6 de este capítulo no la repite: la remite y explica el patrón completo (leer el
rango, trabajar en el arreglo, escribir el resultado). Si hace falta otra medida, se
ejecuta en Excel y se declara como la anterior.

### H9 · Lo aprendido en el capítulo 6 se aplica desde la primera línea

Bloques de solo VBA auditados por `ejecutar_vba.py`; un error de ejecución (el 9) queda
registrado por el arnés; sonda a 320 y 375 px; gráficas que se vuelven a medir; recorrido
en el iPhone; lo que se vio en un solo equipo se dice así; frases citadas que no dicen
más que su pasaje.

## 3. Decisiones que le pido

1. **D09, el índice en pseudocódigo.** Recomiendo que el pseudocódigo empiece en 1, como
   R, como se cuentan las cuotas y las filas de la hoja, y que el VBA del curso declare
   siempre los dos límites (`Dim cuota(1 To 12)`), sin depender de `Option Base`. Python
   queda como el lenguaje que empieza en 0, y se explica. `memoria[0]` del capítulo 1 se
   deja como está, con una frase: ahí el índice es una dirección de memoria. Alternativas:
   empezar en 0, o dejar que cada arreglo lo declare.
2. **`Option Base`.** Recomiendo enseñarlo solo para leer macros ajenas, y que ninguna
   rutina del curso lo use. El `IndicesInteractivo` del plan maestro pasaría a comparar
   `(0 To n-1)` con `(1 To n)` y con Python y R.
3. **Python y R.** Recomiendo listas y listas de listas en Python, sin `numpy` (no pide
   instalar nada), y vectores y `matrix` en R. `numpy` iría a «Para profundizar».
4. **Importar a Zotero** las páginas de Microsoft, Python y R que se lean en la fase 1;
   la lista exacta se la presento antes de importar.
5. **Los libros impresos.** ¿Puede hacerme llegar el capítulo de arreglos de Joyanes
   2003, Cairó 2005, López Román 2003 u Oviedo 2005 (fotos o escaneo)? Si no, van a
   «Para profundizar» sin citarse.
6. **La matriz de covarianzas.** Recomiendo mantener el caso con datos inventados y
   limitar la lectura a lo aritmético, con la interpretación financiera como criterio del
   docente; o usted aporta una fuente de teoría de portafolio y se cita.
7. **«Ordenarlos»**, la promesa del capítulo 5: mayor y menor de un arreglo en la sección
   3 y corregir la frase del capítulo 5 (recomendado), o añadir un ordenamiento.
8. **Las siete secciones del plan maestro**, ¿se mantienen? Recomiendo mantenerlas.
9. **El ritmo de los puntos de control.** Como en el capítulo 6 (uno por sección), o
   agrupados: tras la sección 2 (tono), tras la 4, tras la 7. Recomiendo agrupados.
10. **El banco.** Borradores en el vault y copia a `Banco Moodle/` con su orden, como en
    el capítulo 6; sin push.

## 4. Fases

Una rama por fase, cada una sobre la anterior. Nada se fusiona a `main` hasta el cierre.

- **Fase 0 — Plan.** ⏸ Punto de control 0 (este documento).
- **Fase 1 — Inventario, fuentes y archivo.** Notas de hilo por cada promesa de H2;
  lectura de las páginas de H5 con sus pasajes en el vault; lista para importar a Zotero;
  ficha `Cap 07` y conceptos; archivo creado desde `lp-base.html` con la demostración
  retirada, `CONFIG` y `curriculum`; medida de H7. ⏸ Punto de control 1.
- **Fase 2 — Los tres artefactos**, locales del capítulo, con datos ejecutados. Sonda a
  320 y 375 px. ⏸ Punto de control 2.
  *Hecha el 2026-12-02 salvo el VBA: los tres bloques que alimentan los artefactos están
  ejecutados en Python y R; en Excel, pendientes de que el docente apruebe el control de
  pantalla para pegar el módulo.*
- **Fases 3 a 9 — Una sección por fase**, con motivación, texto citado, código ejecutado
  en los cuatro lenguajes (VBA en Excel), ejercicios probados hasta el veredicto, notas
  del vault y registro de afirmaciones. ⏸ Según la decisión 9.
- **Fase 10 — Portada, evaluación, glosario y cierre.** Cuestionario de diez respondido
  entero; «Lo que viene» cotejado con el plan del capítulo 8.
- **Fase 11 — Coherencia hacia atrás, banco y teléfono.** Promesas de H2 cotejadas; los
  bloques de los capítulos 1, 2, 5 y 6 que D09 obligue a tocar; borradores del banco;
  todo el VBA en Excel; sondas; recorrido en el iPhone; `index.html`.
- **Fase 12 — Lectura crítica final y fusión.** ⏸ Punto de control final.

## 5. Cuota de ejercicios — distribución tentativa

| | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 |
|---|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| Cuota del curso | 3–4 | 2–3 | 2 | 1–2 | 1–2 | 1 | 2 | 1–2 |

Fijos por el plan maestro: dos E3 (índice fuera de rango; `ReDim` sin `Preserve`), un E1
de recorrido con acumulador sobre un flujo de caja y un E7 de lectura de una matriz. El
reparto fino se fija en el punto de control 1.

## 6. Riesgos

| | Riesgo | Qué se hace |
|---|---|---|
| R1 | Capítulo apoyado solo en documentación del fabricante | Decisión 5; se declara en la ficha |
| R2 | Afirmaciones de finanzas sin fuente en la sección 7 | Decisión 6 |
| R3 | D09 obliga a tocar capítulos publicados | Se hace en la fase 11, con su verificador y su sonda |
| R4 | `VisualizadorArray` obliga a tocar LP-CORE | Se mide en la fase 1 |
| R5 | Las ejecuciones en Excel piden que usted esté presente | Se agrupan al final de cada fase |
| R6 | Otras sesiones trabajan en el repositorio | Rama propia; `git add` con rutas explícitas |

## 7. Lo que este plan no hace

- No sube el banco a GitHub ni toca Moodle.
- No cambia LP-CORE sin decidirlo en un punto de control.
- No escribe el capítulo 8; registra lo que el 7 le promete (pasar un arreglo a una
  función es de allí).
