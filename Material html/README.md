# Material HTML — Lógica de Programación Financiera

Cada capítulo es **un archivo HTML autocontenido**: se abre con doble clic, sin
servidor, sin `npm`, sin build. El portal que los enlaza es el `index.html` de la
**raíz del repositorio**, y es lo que publica GitHub Pages; no vive en esta
carpeta para que Pages lo sirva sin rutas con espacios. React, Tailwind, Plotly y MathJax se cargan desde
CDN, de modo que **hace falta conexión a internet** la primera vez (después el
navegador los cachea). Si se necesitara uso sin conexión, habría que descargar
esas seis librerías al disco; hoy no está hecho.

**Tailwind tiene respaldo.** El 2026-11-03, un iPhone que no resolvía
`cdn.tailwindcss.com` mostraba los cinco capítulos desarmados: sin Tailwind, la
barra lateral no se esconde y nada tiene su sitio. Desde ese día el `head` carga
la versión fijada (`/3.4.17`) y, si no llega, la copia de
`_vendor/tailwind-3.4.17.js`, que se publica junto a los capítulos. La copia solo
está en el sitio y en el repositorio: un capítulo descargado como archivo suelto
sigue necesitando el CDN. Para cambiar de versión hay que cambiar las tres
cosas juntas: la URL del CDN, el archivo de `_vendor/` y su nombre en el
respaldo.

## Estructura

```
Material html/
├── 01_LPF_Introduccion.html      … 08_LPF_Funciones.html
├── _fuentes/
│   ├── referencias.json          las fuentes del curso, exportadas de Zotero (CSL-JSON)
│   ├── apa-es.csl                APA 7 con «y» en vez de «&» entre autores
│   └── afirmaciones/NN.yaml      qué pasaje se apoya en qué fuente, y quién la leyó (GENERADO)
└── _plantilla/
    ├── lp-base.html              PLANTILLA GENERADA — no se edita a mano
    ├── lp-core-extra.jsx         componentes nuevos (fuente)
    ├── lp-demo.jsx               capítulo de demostración + App (fuente)
    ├── lp-demo-referencias.html  isla de referencias de la demo (GENERADA)
    ├── ensamblar.py              genera lp-base.html
    ├── migrar.py                 estampa la librería y el App en un capítulo
    ├── verificar.py              comprueba los capítulos
    ├── fuentes.py                lo que comparten los tres guiones de fuentes
    ├── exportar_zotero.py        Zotero → _fuentes/referencias.json
    ├── estampar_referencias.py   referencias.json → isla LP-REFS del capítulo
    ├── registrar_afirmaciones.py notas del vault → _fuentes/afirmaciones/NN.yaml
    ├── comprobar_fuentes.js      reglas 30 y 32: figuras y menciones sin fuente
    ├── pruebas_fuentes/          seis fuentes ficticias, para la demo y las pruebas
    ├── ejecutar_salidas.py       ejecuta el código y contrasta lo que declara
    ├── ejecutar_vba.py           lo mismo para VBA, en Excel
    └── sonda_navegador.mjs       lo que el panel de vista previa no puede medir
```

## Flujo de trabajo

**Para crear un capítulo:** copiar `_plantilla/lp-base.html`, cambiar el objeto
`CONFIG` de la cabecera del script, y reemplazar las secciones de demostración
por el contenido real. El bloque delimitado por
`/* === LP-CORE INICIO === */` … `/* === LP-CORE FIN === */` **no se toca**.

**Para cambiar un componente compartido:** editar `_plantilla/lp-core-extra.jsx`,
regenerar, y volver a estampar el bloque en los capítulos ya escritos con
`migrar.py`. Estampar a mano es justo lo que la comprobación 1 existe para
detectar.

No todos están ahí. `Box`, `CalloutPro`, `Eq`, `Pipeline`, `Tabs`, `Accordion`,
`Reto`, `MCQ`, `Quiz`, `usePlotly`, `ChartFrame` y `Termino` viven en el bloque
LP-CORE de `01_LPF_Introduccion.html`, de donde `ensamblar.py` los toma: se
editan ahí, entre los centinelas, y después se regenera y se reestampa igual.
Es el único caso en que se toca un bloque LP-CORE a mano. Así se le añadió
`fuente` a `ChartFrame` el 2026-11-10.

```bash
python3 "Material html/_plantilla/ensamblar.py"     # fuentes  → lp-base.html
python3 "Material html/_plantilla/migrar.py"        # plantilla → capítulos
python3 "Material html/_plantilla/verificar.py"     # comprueba
node "Material html/_plantilla/sonda_navegador.mjs" # y en un Chrome de verdad
```

`migrar.py` no acepta opciones que no conoce: sale con 2 sin escribir nada.
Hasta el 2026-10-27 las ignoraba, y un `--help` estampaba los cinco capítulos.

**`sonda_navegador.mjs`** abre cada capítulo como `file://` en un Chrome sin
ventana y recorre todas sus lecciones. Tiene seis modos:
- `file`, el de omisión: monta, guarda y no da errores de JavaScript;
- `375`: nada se sale a 375 px y el botón del menú no queda encima de lo que se
  desplaza: por debajo de `lg` vive sobre una barra fija (`#barra-movil`) que
  lleva «Lección N de M»;
- `320`: lo mismo a 320 px. Es el ancho al que Safari dibuja la página en un
  iPhone cuando está ampliada: el 2026-11-15 el sitio publicado tenía el zoom de
  página de Safari cerca del 125 % en un iPhone 15 Pro, y coincidía línea por
  línea con la emulación a 320. A 375 px pasaban cosas que a 320 se cortaban: se
  corre en los dos anchos. En estos dos modos la línea de cada lección puede traer
  «(N en bloques plegados)»: son líneas de código que un bloque plegado recorta
  hasta que se despliega, y **no son un fallo**. Lo que se sale fuera de un
  bloque plegado sí lo es, y sale con ✗ (hasta el 2026-11-16 decía «N
  recortados», y se leyó como defecto durante seis fases del capítulo 3);
  En `375` y `320` mira también **lo que sobresale de su tarjeta** sin salirse de la
  pantalla: un ancho mínimo fijo dentro de una tarjeta con relleno lo provoca (visto
  en un iPhone el 2026-12-16, en el `Comparador`). Un mínimo se escribe
  `min-w-[min(260px,100%)]`, no `min-w-[260px]`.
  En `375` y `320` mira también **las gráficas entrando por la barra lateral**. La
  sonda avanza con «Siguiente», y así nunca veía lo que pasa en un teléfono: la
  barra comprime el contenido mientras está abierta, y una gráfica dibujada con
  ese ancho que no se vuelva a medir queda de unos píxeles en Safari, o con los
  700 px por omisión de Plotly, fuera de su caja, en Chrome (visto en un iPhone
  el 2026-11-25, en la gráfica del capítulo 6; la del 5 estaba igual). Ahora, a
  cada lección con gráfica se entra otra vez desde la barra, y la gráfica tiene
  que medir lo que su contenedor. La prueba negativa anula `ResizeObserver` y
  exige que la gráfica salga mal. El arreglo está en `usePlotly`, que observa
  el ancho de su contenedor;
- `sin-almacen`: con `localStorage` lanzando, como en una ventana privada;
- `sin-cdnjs`;
- `sin-tailwind`: `cdn.tailwindcss.com` no resuelve, y Tailwind tiene que llegar
  de `_vendor/`.

En todos comprueba que **cada lección se abre en su comienzo aunque se venga del
final de la anterior**. La sonda avanzaba con «Siguiente» sin haber bajado, y así
nunca vio lo que pasa al terminar de leer: el `App` subía con un desplazamiento
suave (`scrollTo` con `behavior: 'smooth'`), y viniendo del final de una lección
la nueva quedaba abierta en su final (visto en un iPhone el 2026-12-08, en
cuatro cambios de lección del capítulo 8; el defecto era de los ocho). Ahora baja
hasta el fondo antes de cada «Siguiente» y mira dónde quedó la que sigue. La
prueba negativa anula la subida del `App` y exige que la lección salga abierta
más abajo. El arreglo está en el `App` (`lp-demo.jsx`): `cont.scrollTop = 0`, de
una vez. Quien cambie esa línea no vuelve al desplazamiento suave.

En todos busca además **palabras pegadas**. JSX borra el salto de línea entre un
texto y una etiqueta: `…2008 llama` seguido en la línea siguiente de
`<strong>operador…` se pinta «llamaoperador». No da error ni se sale de nada;
solo se ve leyendo. La sonda mira en el DOM cada etiqueta en línea pegada a una
letra o una cifra del texto vecino, y falla. El arreglo es `{' '}` al final de
la línea de texto; `data-pegado-ok` calla un caso buscado. Solo ve lo que está
pintado: lo que hay dentro de una solución plegada se revisa en el código.

Y busca **etiquetas de ejercicio fuera de su tarjeta**. La etiqueta del tipo
(«E7 · Interpretación») se coloca midiendo dónde empieza su tarjeta. Cuando el
capítulo se abría directamente en una lección guardada, la medida se tomaba
antes de que Tailwind generara los estilos: la etiqueta caía miles de píxeles
más abajo y la lección ganaba un tramo vacío al final. Entrando por
«Siguiente» no pasa, y la sonda siempre entraba así. Ahora, además de mirar
cada lección al pasar, vuelve a cada una que tenga etiquetas, **recarga la
página** y mira otra vez. Regla para cualquier componente que se mida a sí
mismo: lo que la medida necesita va en `style`, no en una clase de Tailwind, y
se vuelve a medir con un `ResizeObserver`.

**Lo que la sonda no ve, y solo se vio en un teléfono** (2026-11-15): con
`100vh`, Safari de iPhone deja el documento más alto que la pantalla y lo
desplaza entero; el `App` usa `100dvh`. Y el contenido que se desplaza lleva
`overscroll-contain`, para que llegar a su tope no arrastre la página ni la
recargue. Para probar en el teléfono antes de publicar: un servidor de archivos
en la red local (`python3 -m http.server --bind 0.0.0.0`) y la IP del Mac.

En todos exige además que Tailwind haya aplicado sus estilos. Hasta el
2026-11-03, un capítulo sin estilos pasaba la sonda. Existe porque el panel de vista previa no sirve para
eso: abre los `file://` como URL `data:`, congela las animaciones, y en él
`requestAnimationFrame` no corre y `ResizeObserver` no notifica. Cualquier
componente que se mida a sí mismo da allí una medida vieja sin ningún error.

`migrar.py` estampa dos regiones: el bloque `LP-CORE` y el `App`. El `App`
también, porque es plantilla: todo lo que varía de un capítulo a otro vive en
`CONFIG` y en `curriculum`. Un capítulo heredado se reconoce por no traer
centinelas y se migra; uno ya migrado se reestampa de centinela a centinela.
Acepta `--dry-run` y deja `.bak`. Las dos regiones se vigilan: LP-CORE con la
regla 1 de `verificar.py` y el `App` con la 23. Un cambio en cualquiera de ellas
se hace en su fuente (`lp-core-extra.jsx`, `lp-demo.jsx`), no en el capítulo:
la siguiente reestampada lo desharía.

**Para cambiar el `head`** (CSS, librerías, configuración de Tailwind):
editarlo en `01_LPF_Introduccion.html`, que es la fuente de `ensamblar.py`,
regenerar, y copiar el mismo cambio al `head` de los demás capítulos: `migrar.py`
no lo estampa. La comprobación 20 de `verificar.py` exige que todos los `head`
sean el del 1 salvo el `<title>` y la descripción.

`verificar.py` comprueba treinta y tres cosas —la 13 sobre la plantilla, la 29
sobre `_fuentes/referencias.json`, las demás sobre cada capítulo— y devuelve ≠ 0
si algo falla. Una opción que no conoce lo hace salir con 2, sin verificar
nada: hasta el 2026-11-10 la ignoraba, y un `--con-salida` sin la ese daba verde
sin ejecutar el código. Aquí van las doce primeras; las siete de las fuentes
(26 a 32) están más abajo, y la lista completa, con el porqué de cada una, es
el docstring del guion:

1. **Deriva** — el bloque LP-CORE de cada capítulo debe coincidir byte a byte
   con el de `lp-base.html` (comparación SHA-256).
2. **Cuota de ejercicios** — la taxonomía E1…E8; E1, E3 y E7 son obligatorios.
   Use `--sin-cuota` mientras un capítulo está a medias.
3. **Componentes sin definir** — todo `<Componente>` usado debe existir.
4. **CodeTabs completos** — cada bloque de código debe traer los cuatro
   lenguajes: `pseudo`, `python`, `r`, `vba`.
5. **Motivación** — cada sección del `curriculum` debe abrir con `<Motivacion>`.
6. **Ejercicios multilingües** — si un ejercicio se presenta en varios lenguajes, debe traerlos los cuatro; y `DetectaError` no puede usar una `lineaCorrecta` fija cuando sus líneas cambian con el lenguaje.
7. **Salida** — dentro del bloque y con el prefijo de su lenguaje; sin propiedades `salidas={...}` sobrevivientes.
8. **Texto por lenguaje** — un `DetectaError` con `lineas` multilingüe no puede citar «la línea N» en un `enunciado` o una `explicacion` fijos. Es la 6 aplicada a la prosa: se arregla la clave y se deja el texto.
9. **Salidas ejecutadas** — la salida declarada tras `#>` es la que el código produce de verdad. Vive en `ejecutar_salidas.py`, que corre procesos y tarda; se pide con `--con-salidas`.
10. **Contraste** — ningún color por debajo de 3,0:1 sobre el fondo de la página se usa como texto sin confirmar. Sale como **aviso**, no como falla, y a propósito: ver más abajo.
11. **Enunciados** — ningún ejercicio pide escribir un programa desde cero.
12. **Preguntas imposibles** — ninguna pregunta con más de una opción
    `correcta: true` olvida `multiple: true`. Ver abajo: es un defecto que no se
    ve en pantalla y que hace la pregunta inacertable.

```bash
python3 "Material html/_plantilla/verificar.py" --con-salidas
```

La 9 solo ejecuta **Python y R**, y solo los bloques que **declaran** salida: uno
sin `#>` no afirma nada que comprobar, y muchos bloques del material no son
programas —`TRAZA_CODIGO` lleva los números de línea incorporados, otros traen un
error deliberado—, así que ejecutarlos produciría fallos que no son fallos. El
pseudocódigo no es ejecutable y VBA se verifica en Excel real; ambos se declaran
omitidos en el informe en vez de darse por buenos en silencio.

VBA se ejecuta aparte, con `ejecutar_vba.py`, porque necesita Excel (sirve Excel
para Mac). El guion arma con los bloques que declaran `'>` un módulo de arnés y
lo deja en el portapapeles. Se pega una vez en el editor de VBA, en un libro
nuevo: Herramientas › Macro › Editor de Visual Basic, Insertar › Módulo, ⌘V.
Después el guion lo corre por AppleScript y compara, igual que la regla 9:

```bash
python3 "Material html/_plantilla/ejecutar_vba.py" preparar 05_LPF_*.html
python3 "Material html/_plantilla/ejecutar_vba.py" comparar
```

El módulo solo se vuelve a pegar si cambia el código VBA. El arnés se identifica
por la huella de lo que se pega, así que corregir una salida declarada pide
`preparar` otra vez, no pegar; `preparar` avisa cuando el código no cambió.

`Debug.Print` se cambia por `Print #`, que imprime con las mismas reglas, y
`MsgBox` e `InputBox` por versiones que escriben en el mismo canal o leen de una
cola (`--incluir NOMBRE=250000,-1` corre un bloque que lee datos). La única
diferencia que se perdona, y se informa, es el separador decimal: lo pone la
configuración regional, y un Excel en español de Colombia escribe `916799,93`
donde el material declara `916799.93`.

**Un bloque puede declarar variables de módulo** (desde el 2026-12-08, por la
sección de ámbito del capítulo 8). VBA exige las declaraciones de módulo antes del
primer procedimiento, y en el arnés cada bloque va detrás de los procedimientos de
la cabecera: dejadas en su sitio, el proyecto no compilaba («Only comments may
appear after End Sub, End Function, or End Property»). El guion las aparta —un
`Private x As Long`, un `Const`, un `Type` entero— y las sube a la cabecera del
módulo, ya con el sufijo `_b<N>`, así que dos bloques pueden declarar el mismo
nombre. Un bloque sin procedimientos no se toca: va entero dentro de un `Sub` y
ahí un `Dim` es una variable local. Prueba negativa del 2026-12-08: con dos
bloques que declaran `Private llamadas As Long`, un `Const` y un `Type`, el guion
anterior dejaba cuatro declaraciones después de un procedimiento y el de ahora
ninguna; en Excel, el módulo anterior no compiló (2026-12-07) y el nuevo corrió y
coincidió (arnés `efe2267a7d`). Los siete capítulos publicados no traían ninguna:
su arnés es idéntico, byte a byte, al de antes del cambio (`565322daa1`).

**`comparar` espera a Excel dos minutos** y no más (`--espera SEGUNDOS` lo cambia).
Con un error de compilación Excel muestra un aviso y no contesta hasta que alguien
lo acepta; el 2026-12-07 el guion esperó así, y detenerlo a mano y restablecer el
proyecto tumbó Excel. Ahora dice que se mire la pantalla. Si aparece el aviso, se
acepta y se cierra el libro de pruebas sin guardar antes de corregir.

**Las fórmulas escritas desde VBA** (desde el 2026-12-08). Una fórmula que llama a
una función del bloque (`Range("C1").Formula = "=MiVPN(A1:A5,A7)"`) quedaba
apuntando a un nombre que ya no existía, porque el sufijo no entraba en las
cadenas, y la celda daba `Error 2029`. Ahora, en una cadena que empieza por `=`,
el nombre de un procedimiento del bloque seguido de paréntesis lleva también el
sufijo. Las demás cadenas no se tocan. Prueba negativa, por código: con
`"=Doble(21)+SUM(1,2)"` sale `"=Doble_b3(21)+SUM(1,2)"`; `"Doble(21) es la
fórmula"` y `"=Doble sin paréntesis"` salen iguales; y el arnés de los capítulos 1
a 7 no cambia (`565322daa1`, 93 bloques, el mismo módulo byte a byte). Lo que no
reconoce: una fórmula armada por trozos (`"=" & nombre & "(A1)"`). Y lo que toca
de más: un mensaje que empiece por `=` y nombre la rutina con paréntesis
(`Debug.Print "=Doble(21) es la fórmula"`) también recibe el sufijo; no es
silencioso, porque `comparar` lo muestra como diferencia. `UDF_HOJA` corrió en
Excel con el arnés nuevo el 2026-12-08 (arnés `64853935f4`, 18 bloques del
capítulo 8) y su salida coincide.

**El arnés solo informa un error si la rutina se interrumpió** (desde el
2026-12-08). Antes llamaba a cada bloque con `On Error Resume Next` y, al volver,
miraba `Err.Number`. Una rutina puede terminar con un número sobrante sin haberse
detenido: en el capítulo 8, `UDF_NO_ACTUA` escribe en una celda una fórmula cuya
función falla, la celda muestra `#VALUE!`, la rutina sigue hasta el final y
`Err.Number` queda en 40040 (medido en Excel con una rutina de prueba: 40040
justo después de asignar la fórmula y 0 después de llamar la misma función desde
VBA). `comparar` añadía una línea `@@ERROR 40040` que el bloque no declara. Ahora
el arnés llama a la rutina por un `Sub` intermedio, `EntrarArnes_b<N>`, que
levanta una marca cuando la rutina vuelve; un error sin manejar salta ese `Sub`,
cae en el `On Error Resume Next` del arnés con la marca abajo, y solo entonces se
escribe `@@ERROR`. Prueba negativa, en Excel, con
`_plantilla/pruebas_vba/arnes_interrupcion.html`: un bloque que pide una casilla
que no existe sigue dando `@@ERROR 9 Subscript out of range`, uno que maneja su
propio error y termina con `Err.Number` en 11 no escribe ninguno, y uno que sale
antes del final por `Exit Sub`, sin error, tampoco (este tercero se añadió y corrió
el mismo día, con el capítulo 8: arnés `fac2f21461`, 29 de 29). El mismo día
corrieron con el arnés nuevo esos dos bloques y los de los capítulos 6, 7 y 8
(arnés `24ae51cfb5`, 75 bloques): 74 coinciden, `UDF_NO_ACTUA` entre ellos. El
capítulo 7 solo, en un libro nuevo, da 26 de 26 (arnés `7d683291da`). El cambio
mueve los bytes del arnés de todos los capítulos. Los capítulos 1 a 5 corrieron con
él el 2026-12-08, juntos en un libro nuevo porque ninguno de sus bloques usa la hoja
(arnés `e0b9651f09`, dos módulos, 58 bloques contando doce variantes de una pregunta
del banco): las 58 salidas coinciden, doce de ellas salvo la coma decimal de ese Excel.

**Los bloques de un arnés comparten la hoja.** El bloque que no coincidió en la
corrida conjunta fue `INTERESES_EN_BLOQUE`, del capítulo 7: cuenta las filas de su
tabla con `CurrentRegion`, y los bloques que corrieron antes en el mismo libro
habían dejado datos pegados a esa región. Contó seis filas en vez de
cinco y se detuvo con el error 13. No es un defecto del bloque ni del arnés: es
correr dos capítulos en un libro. Un capítulo se corre en un libro nuevo, solo.

**Las salidas del pseudocódigo se cotejan con las de Python** (regla 25, desde el
2026-11-02). Las `//>` no las ejecuta nada; las `#>` de Python del mismo bloque sí,
con la regla 9. La regla compara las dos listas después de quitar tres
diferencias legítimas, y ninguna otra:
- la coma de miles de Python;
- los espacios de más, que esa coma y `print(a, b)` cambian;
- `True` y `False` frente a `Verdadero` y `Falso`.

Es un **aviso**. Un bloque que escribe otra cosa a propósito va en
`COTEJO_DISTINTO`, con lo que declara su pseudocódigo: si eso cambia, vuelve a
avisar. VBA queda fuera, porque imprime distinto a propósito (el espacio del
signo y las zonas de 14 columnas de `Debug.Print`), y lo coteja
`ejecutar_vba.py` en Excel.

**Lo que ninguna regla mira: las cifras fuera de los bloques.** Las reglas 9 y 25 y
`ejecutar_vba.py` comprueban lo que va tras `#>`, `//>` y `'>`. Nadie mira el número de
vueltas que se dice en la prosa, el saldo de un distractor o la cifra de una
justificación. En la auditoría del capítulo 5 se ejecutaron unas 240 de esas
cifras en Python y en R, y salieron:
- un distractor cuya multiplicación no daba lo que decía;
- cuatro cifras calculadas con un valor distinto del que muestra el enunciado.

Hasta que haya una regla, al cerrar cada capítulo se hace esa auditoría a mano
(Tarea 3.3 de su plan).

`ensamblar.py` además **falla si Font Awesome es anterior a 6.5**: varios iconos
del material (`fa-clipboard-question`, `fa-money-bill-trend-up`,
`fa-magnifying-glass-chart`) no existen en versiones previas y aparecen como
huecos en blanco, sin ningún error en consola.

**Para ver un capítulo con la interactividad funcionando**, basta abrirlo con
doble clic. Para servirlo (útil al depurar):

```bash
python3 -m http.server 8777 --directory "Material html"
```

## Convenciones de autoría

### Toda sección abre con una motivación

Es obligatorio y lo comprueba `verificar.py`. La motivación **no resume lo que
viene**: da una razón para seguir leyendo. Receta, en un máximo de ~80 palabras:

1. una **escena concreta** del sector financiero (personas, cifras, un plazo);
2. la **tensión o el costo** que esa escena revela;
3. el **`gancho`**: la pregunta que la sección viene a responder.

```jsx
<Motivacion icon="fa-money-bill-trend-up"
    gancho="La diferencia no es saber más Excel: es saber descomponer el problema en pasos.">
    Son las 8 de la mañana y a dos analistas les entregan el mismo archivo…
</Motivacion>
```

Lo que hay que evitar: abrir con «En esta sección estudiaremos…». Eso es un
índice, no una motivación, y el estudiante ya lo tiene en la barra lateral.

### El nombre del capítulo se escribe igual en cinco sitios

El mismo capítulo aparecía con cuatro nombres distintos —«Capítulo 4: Control
selectivo» en la pestaña, «Control selectivo» en la barra lateral, «Evaluación
final · Unidad 1» en el cuestionario del 1— porque cada uno se escribió por
separado y nada los comparaba. Se unificaron el 2026-09-22.

El nombre va en **minúscula de oración**: mayúscula solo en la primera palabra
y en los nombres propios. «Introducción a algoritmos», no «a Algoritmos»; las
siglas se respetan, «Entorno de programación VBA».

| Sitio | Forma |
|---|---|
| `<title>` del capítulo | `Lógica de Programación Financiera — NN · Nombre` |
| `<meta name="description">` | `Capítulo N del material de Lógica de Programación Financiera: …. Universidad Santo Tomás.` |
| `CONFIG.titulo` | `Nombre` a secas — el `App` le antepone `Capítulo NN · ` |
| Título del `Quiz` final | `Evaluación · Capítulo NN — Nombre` |
| `<h3>` de la tarjeta en `index.html` | `Nombre` a secas |

Las cuatro primeras filas viven en el capítulo; la quinta, en el portal. Al
publicar un capítulo hay que tocar las cinco, y `verificar.py` **no** lo
comprueba: no lee `index.html`.

### Paleta institucional USTA

Idéntica a la del material de referencia. **No se inventan colores de marca.**

| Rol | Hex | Uso |
|---|---|---|
| `primary` | `#3D008D` | Color de marca, degradados, texto destacado |
| `secondary` | `#ED1E79` | Títulos `h3`, foco, acentos |
| `navy` | `#001A4D` | Cabecera lateral, títulos `h4`, cuerpo oscuro |
| `gold` | `#FDB913` | **Solo acento sobre fondo oscuro** — ver abajo |
| `teal` | `#0E7490` | Acento secundario |

⚠️ **El gold nunca va como texto sobre fondo claro:** da 1,66:1 de contraste, muy por debajo del mínimo WCAG AA (3,0:1 para texto grande). Su lugar es la barra lateral navy y los iconos. El material tuvo justo ese defecto —títulos de sección en gold a 1,99:1— hasta el 2026-08-04.

Antes de introducir un color nuevo, medir su contraste sobre `#F8FAFC`. Lo mide
la comprobación 10, que avisa de cada uso `text-<color>` de un color por debajo
del mínimo, y también de los hexadecimales escritos a mano en `text-[#…]` o en un
`color:` en línea.

Sale como **aviso** y no como falla porque el mismo color puede ser correcto o
incorrecto según lo que lo envuelva: `text-gold` está bien dentro del navy de la
barra lateral y mal sobre el fondo claro. Distinguirlos exige saber qué elemento
contiene a cuál, y el análisis estático no lo resuelve de forma fiable; un
veredicto automático daría confianza falsa.

Los **iconos** quedan fuera de la regla —un `<i>` no es texto, y la convención ya
dice que el lugar del gold son la barra lateral y los iconos—, así que el
`fa-dumbbell` de `Reto` no avisa. Se auditan la librería y el capítulo por igual:
la zona examinada empieza donde empieza el JSX, no en `LP-CORE FIN`, para que
nadie deje de mirar los componentes compartidos.

Un uso ya revisado se calla escribiendo `contraste-ok` en su línea o en la
anterior, con el motivo:

```jsx
{/* contraste-ok: el gold va sobre el navy de `lp-header`, no sobre el fondo claro */}
<p className="text-[0.65rem] uppercase tracking-widest text-gold font-bold">Universidad Santo Tomás</p>
```

Sin esa válvula el aviso saldría en cada ejecución para siempre, y un aviso que
siempre está ahí deja de leerse.

### Las fuentes: se citan con una clave y nunca se teclean

Las fuentes viven en Zotero. De ahí salen a `_fuentes/referencias.json`, y de
ahí a cada capítulo, ya formateadas en APA 7, en una **isla**: un
`<script type="application/json" id="lp-referencias">` entre los centinelas
`<!-- === LP-REFS INICIO … -->` y `<!-- === LP-REFS FIN === -->`, después del script
de Babel. Ni la lista ni la isla se editan a mano.

```bash
python3 "Material html/_plantilla/exportar_zotero.py" --coleccion "LPF Lógica de Programación Financiera"
                                                                             # Zotero → referencias.json
python3 "Material html/_plantilla/registrar_afirmaciones.py"                 # vault → afirmaciones/NN.yaml
python3 "Material html/_plantilla/estampar_referencias.py"                   # referencias.json → capítulos
python3 "Material html/_plantilla/verificar.py"                              # reglas 26 a 32
```

`exportar_zotero.py` lee la API local de Zotero (solo lectura, sin plugins) y
necesita Zotero abierto: sale con 2 si no responde.

- **La colección** se busca por nombre a cualquier profundidad —la del curso
  cuelga de «Docencia»—, y se exportan sus ítems y los de todas sus
  subcolecciones (`1 Básica`, `2 Complementaria`, `3 Fuentes primarias`,
  `4 Datos y software`). Un ítem que está en varias sale una vez. Si hay dos
  colecciones con ese nombre, sale con 1 y dice la ruta de cada una.
- **La clave** de cada fuente es el campo «Clave de cita» del ítem, en
  minúsculas y sin espacios (`^[a-z][a-z0-9_-]*$`). Si ese campo está vacío, se
  toma de una línea `Citation Key: clave` del campo Extra: ahí queda la clave
  de una referencia importada de un archivo RIS, porque el traductor RIS de
  Zotero ignora la etiqueta `ID`. Un ítem sin clave en ninguno de los dos, con
  la clave repetida o mal formada hace que salga con 1 sin escribir.
- **Solo exporta los campos de una lista blanca**: el resumen, las notas —y con
  ellas el Extra, con su línea `Citation Key:`— y las rutas de los adjuntos no
  salen del computador.

`estampar_referencias.py` necesita `pandoc`; por eso es un guion aparte de
`migrar.py`. Acepta `--dry-run`, que muestra cada entrada como va a quedar —es
lo que se coteja con la bibliografía que da Zotero—, `--comprobar`, que no
escribe y sale con 1 si algo cambiaría, y `--sin-copia`. Como `migrar.py`, sale
con 2 ante una opción que no conoce. `--demo` regenera la isla de la plantilla
(`lp-demo-referencias.html`) con las fuentes ficticias de `pruebas_fuentes/`;
después hay que ensamblar.

`registrar_afirmaciones.py` escribe `_fuentes/afirmaciones/NN.yaml`, la parte
pública de las notas de afirmación del vault (`Vault/Afirmaciones/`, en la
carpeta principal del repositorio; el guion la encuentra aunque se ejecute
desde un worktree, y solo la lee). Entran las notas del capítulo con
`clase: citada` y `estado: verificada` o `resuelta`, y de cada una sale una fila: `id`,
`seccion`, `ancla`, `clave`, `loc`, `tema`, quién leyó el pasaje, cuándo y por
qué medio, y el sha256 del extracto de la fuente. **El extracto no se copia
nunca**: es de una obra ajena y el repositorio es público. Sale con 2 si no
alcanza el vault, y con 1, sin escribir ese capítulo, si una nota verificada
está incompleta. El archivo no se edita a mano.

Si tarda minutos sin imprimir nada, no está colgado. La carpeta del curso está
en iCloud Drive, y con «Optimizar almacenamiento» iCloud quita del disco el
contenido de las notas que llevan tiempo sin abrirse; cada lectura las descarga
en algo más de un segundo. El guion las cuenta antes de empezar y avisa de
cuántas son y cuánto va a tardar. Se ven con
`find Vault/Afirmaciones -type f -flags +dataless`.

En el capítulo:

```jsx
…la cartera se clasifica por altura de mora <Cita k="clave" loc="p. 12" />.   {/* (Autor, 2024, p. 12) */}
Según <Cita k="clave" narrativa />, …                                         {/* Autor (2024) */}
<Cita k="una; otra" pre="véase" />                                            {/* (véase Autor, 2019; Otro, 2024) */}

<ChartFrame id="…" caption="…" fuente="clave" />
<ChartFrame id="…" caption="…" fuente={{ k: 'clave', loc: 'cuadro 2' }} />
<ChartFrame id="…" caption="…" fuente={{ ilustrativo: true }} />

<Fuente k="clave" loc="cuadro 2">adaptado de</Fuente>   {/* debajo de una tabla */}
<Fuente propia />
<Fuente ilustrativo />

<Referencias />        {/* una sola vez, al final de la ÚLTIMA lección */}
<ParaProfundizar k="otra; una-mas" />   {/* lo que se recomienda y NO se cita; después de <Referencias /> */}
```

- **La clave se escribe como cadena literal.** `k={clave}` no lo puede leer ni
  el estampador ni el verificador.
- **`loc` es de una sola fuente.** Con varias claves no se sabe de cuál es la
  página: se escribe una `<Cita>` por fuente.
- **`Fuente` lleva exactamente una modalidad:** `k`, `propia` o `ilustrativo`.
- **`<Referencias />` va en la última lección** porque el `App` pinta una sola
  lección a la vez: la cita no es un enlace `#ref-…`, lanza el evento `lp:ir-a`,
  y el `App` cambia a la última lección y lleva a la entrada. «Volver al texto»
  regresa a la cita de la que se salió.
- **`<ParaProfundizar>` lista lo que se recomienda leer y el capítulo no
  cita.** Solo lleva `k`, con las claves como en `Cita`; el título, «Para
  profundizar», y la frase «Lecturas recomendadas. El capítulo no les atribuye
  ninguna afirmación.» son fijos. Va una vez, en la última lección y después de
  `<Referencias />`, y pinta las obras en el orden de la APA, no en el de `k`.
  **Una clave no puede estar citada y recomendada**: citar es atribuirle una
  afirmación a la obra, y lo citado ya sale en «Referencias». Las recomendadas
  no necesitan nota de afirmación —nadie les atribuye nada—, pero sí DOI, ISBN
  o URL: recomendar una obra es mandar a buscarla. No lleva enlaces de práctica
  ni sitios web sueltos: lo que no está en Zotero no entra.
- **Después de añadir, quitar o cambiar una cita o una lectura recomendada se
  vuelve a estampar.** También después de exportar de Zotero o de tocar
  `apa-es.csl`.
- **Toda cita tiene su nota de afirmación.** La clave y el `loc` de la cita son
  los de la nota, y el `ancla` de la nota es un trozo literal del texto que se
  respalda, de 80 caracteres como mucho. Cambiar ese texto obliga a volver a
  leerlo contra la fuente: la regla 31 falla hasta que la nota se actualiza.
  Por dónde se parta el renglón no importa.

Una clave que no está en la isla se pinta como un chip rojo, `[¿cita «clave»?]`
o `[¿lectura «clave»?]`, y escribe en `console.error`: `sonda_navegador.mjs`
falla con eso.

La isla lleva las dos listas por separado —`orden` y `entradas` para lo citado,
`profundizar` para lo recomendado— y cada una se formatea como una bibliografía
aparte: la letra de «2024a» se reparte dentro de cada lista. Desde que existe
`profundizar` el formato es la versión 2; una isla de la versión 1 falla la
regla 28 hasta que se vuelve a estampar.

Las vigilan siete reglas:

26. **Clave citada existe** — literal, en `referencias.json` y en la isla, en
    su lista. Vale igual para las claves de `<ParaProfundizar>`, que además no
    pueden estar citadas.
27. **Referencias exactas** — la isla trae lo que el capítulo cita, lo que
    recomienda, y nada más; si hay citas, un único `<Referencias />` en la
    última lección; y `<ParaProfundizar>`, si lo hay, uno solo, en esa lección
    y después de `<Referencias />`. Un capítulo sin citas, sin lecturas y sin
    isla pasa.
28. **Bloque al día** — la isla es la que el estampador escribiría hoy. La
    `huella` resume lo que entró (las fuentes citadas, las recomendadas, el
    estilo y el idioma) y el `sello` lo que salió; los dos se recalculan sin
    pandoc. `--con-pandoc`
    vuelve a formatear y compara entero: es lo único que ve una isla retocada a
    mano con el sello recalculado.
29. **Entrada verificable** — autor y título; DOI, ISBN o URL; si solo hay URL,
    fecha de consulta; ningún campo fuera de la lista blanca. Una sola vez,
    sobre `referencias.json`. La lista blanca, la clave, el orden y los
    repetidos fallan siempre. Lo demás falla en una entrada que algún capítulo
    cita o recomienda en «Para profundizar», y **avisa** en una que nadie usa:
    la bibliografía puede traer un libro impreso sin ISBN que todavía no
    respalda nada, pero ese libro no se puede citar ni recomendar.
30. **Figura sin fuente** (aviso) — cada `ChartFrame` trae `fuente`, y a cada
    `<table>`, `<figure>` o `<svg>` suelto le sigue un `<Fuente>`.
31. **Afirmación leída** — cada par clave–localizador que el capítulo cita tiene
    su fila en `afirmaciones/NN.yaml`, con quién lo leyó, cuándo y por qué
    medio, y el `ancla` de cada fila sigue en el capítulo. Un `loc` vacío es
    válido. Una fila que respalda algo que el capítulo ya no cita es un aviso.
    Una obra que solo se recomienda no necesita fila.
    Una fila puede decir `respaldo: "imagen"`: lo que se cotejó es un dibujo de la
    fuente —la forma de un símbolo, una gráfica—, que el verificador de citas no
    puede leer. Vale solo para la procedencia de una figura (`<Fuente>`); si una
    frase con `<Cita>` se apoya en una fila así, la regla falla. En el vault la
    nota lleva `respaldo: imagen` y `cotejado_por`, con quién miró la página; sin
    lo segundo, `registrar_afirmaciones.py` no escribe el registro.
32. **Entidad o norma sin cita** (aviso) — el texto nombra una entidad o una
    norma sin un `<Cita>` en el mismo párrafo ni un `<Ilustrativo>` alrededor.
    El léxico es la lista `ENTIDADES_Y_NORMAS` de `comprobar_fuentes.js`.
    Desde el 2026-11-17 incluye «la norma», «la ley» y «la regulación» dichas sin
    nombre —no «la ley de Moore»— y la UVT: el capítulo 4 atribuía a «la norma» algo
    que ninguna decía, y daba por vigente una base «de 4 UVT» que había cambiado.

### Accesibilidad (desde el 2026-12-29)

- **Tablas.** Todo `<th>` lleva `scope="col"` o `scope="row"`, y la celda que
  nombra la fila es `<th>`, no `<td>`. La regla 34 falla si falta el `scope`; no
  ve un encabezado escrito como `td`.
- **Pestañas.** Un grupo de pestañas nuevo lleva `role="tablist"`, `role="tab"`
  con `aria-selected` y `tabIndex` 0 solo en la elegida, su panel
  (`role="tabpanel"`) y `moverEnPestanas`. Las de lenguaje no eligen al mover la
  flecha, porque elegir guarda la preferencia.
- **Botones que quedan elegidos** fuera de unas pestañas llevan `aria-pressed`.
- **Barra lateral y cajón.** Los lleva el `App`: la lección con `aria-current`,
  `inert` en la barra cerrada y en el contenido bajo el cajón, y Escape.
- **Movimiento reducido.** Con `prefers-reduced-motion: reduce` la lección entra
  solo con fundido, las barras de progreso y la lateral no se deslizan, la
  tarjeta no se eleva, el botón del menú no crece y las flechas no giran
  animadas. Los cambios de color y sombra se conservan. Un movimiento nuevo
  lleva `motion-safe:`/`motion-reduce:` o su `@media` en el `head`.
- **Foco.** El anillo propio va en `focus:ring-secondary` pleno: al 60 % medía
  2,58:1 sobre blanco y pleno mide 4,15:1.

### La salida no va en el código de una traza ni de un comparador (regla 33)

El código que reciben `TablaTraza` (`codigo`) y `Comparador` (`a.codigo`,
`b.codigo`) es material del ejercicio. Si trae las líneas `//>`, `#>` o `'>`,
trae la respuesta: en una traza, la salida final es la última fila que el
estudiante llena. Cuando el ejercicio reutiliza un bloque auditado —que debe
conservar su salida, porque es lo que ejecutan `ejecutar_salidas.py` y
`ejecutar_vba.py`—, el código se pasa por `sinSalida`, que es de LP-CORE desde
el 2026-12-07 (antes era un auxiliar copiado en los capítulos 1 y 7) y admite
una cadena o un objeto por lenguaje:

```jsx
<TablaTraza codigo={sinSalida(META_AHORRO)} … />
const CMP_CELDA_TEXTO = sinSalida(EJEC_HOJA_CELDA.vba);
```

La regla 33 avisa —no falla— cuando encuentra salida en ese código, siguiendo
la propiedad hasta el texto: un literal, una constante, `CONSTANTE.vba`. Un
comparador que muestra la salida a propósito, porque es el dato con que se
responde, se indulta con `salida-ok` y el motivo, en la línea del componente o
en la anterior:

```jsx
{/* salida-ok: las tasas que escribe cada versión son el dato con que se responde */}
<Comparador … />
```

Lo que la regla no ve: una salida que el estudiante tiene a la vista en un
`CodeTabs` de la misma lección. En el capítulo 1, la traza de las divisiones
sucesivas ya no muestra `10110`, pero el bloque de arriba sí.

La 30 y la 32 viven en `comprobar_fuentes.js` y salen resumidas, una línea por
regla y capítulo. Lo ya revisado se calla con `fuente-ok` y el motivo en un
comentario, en su línea o en la anterior, como `contraste-ok` en la regla 10:

```jsx
{/* fuente-ok: la tabla resume el bloque de código de arriba */}
<table>…
```

Dentro de la etiqueta de apertura de un componente —entre sus atributos— el
comentario se escribe sin llaves, `/* fuente-ok: … */`; y dentro de un objeto de
JavaScript, como una pregunta del `Quiz`, `// fuente-ok: …`. En medio del texto de
un párrafo no: parte el texto en dos y se come el espacio; ahí se reescribe la frase.

La regla 30 mira `<table>`, `<figure>`, `<svg>` y `ChartFrame`. No ve un interactivo
propio que pinta sus datos sin ninguno de los cuatro (el comparador de los tres ciclos
del capítulo 5), ni las tablas que dibujan `TablaTraza` y `Trazador`. Se decidió no
ampliarla (2026-11-21): una traza muestra el código que tiene encima, que es su fuente,
y avisar de cada una serían decenas de avisos en los cinco capítulos. El interactivo que
calcula datos propios lleva un `<Fuente propia>` a continuación del componente, puesto a
mano; al escribir uno nuevo hay que acordarse.

Los hijos de `<Fuente propia>` completan la frase «Fuente: elaboración propia …»: se
escriben empezando por «con», «a partir de» o «que resume», no repitiendo «elaboración
propia».


El 2026-11-10, al escribirlas, avisaban de 67 figuras y 8 menciones en los
cinco capítulos. No se migró ninguna: solo el capítulo 1 cita, y solo en su
sección 4.

`verificar.py --fuentes DIR` usa otra carpeta de fuentes: es como se prueban las
reglas sobre una copia, y como se verifica `lp-base.html`, cuya demo cita las
fuentes ficticias (`--fuentes _plantilla/pruebas_fuentes`).

**Lo que el estilo no hace bien, visto el 2026-11-10.** Con `lang: es-CO`,
`apa.csl` escribe la fecha completa como «(2024b, marzo 15)» y el rango de
páginas con guion corto, «45-67»; y el tipo `legislation` no sale en formato
APA, así que una norma se registra en Zotero como informe con autor
institucional. Lo primero no lo arregla `apa-es.csl`, que solo cambia «&» por
«y».

### La salida va DENTRO del bloque

Nada de paneles «Salida» aparte: la salida se escribe como comentario, pegada a
la instrucción que la produce. Así se lee sin saltar la vista, caben varias
salidas en un bloque, y **copiar el bloque entrega un guion ejecutable**.

| Lenguaje | Prefijo |
|---|---|
| Pseudocódigo | `//>` |
| Python · R | `#>` |
| VBA | `'>` |

```python
print(f"Interes: {interes:,.0f}")
#> Interes: 2,160,000
```

Esas líneas se pintan en cian con un fondo tenue, para separar *lo que escribió
el docente* de *lo que respondió la máquina*.

⚠️ **Toda salida declarada debe haberse ejecutado.** De eso se encarga
`ejecutar_salidas.py` (comprobación 9): extrae los bloques de Python y R, los
corre y compara su salida real con la declarada. Es la única defensa contra una
salida que envejece mal —una cifra equivocada no se ve en pantalla, se lee como
cualquier otra— y ya cazó un caso en que un `#> 600000` copiado por descuido
contradecía la clave del propio ejercicio.

Solo se auditan los bloques que están dentro de un objeto por lenguaje. Un bloque
suelto de un solo lenguaje no se puede comprobar —`#>` es el prefijo de Python y
de R a la vez, y nada dice cuál es—; el informe los lista como no auditados en
vez de callarlos. Convertirlo a `CodeTabs` lo vuelve auditable.

**Un bloque de solo VBA** —el código que habla con Excel no tiene equivalente en los
otros tres lenguajes— se escribe como objeto con una sola clave,
``const X = { vba: `…` }``, y se pinta con `<CodeBlock lang="vba" code={X.vba} />`. Así
`ejecutar_vba.py` lo mete en el arnés y compara sus `'>`, y la regla 4 no lo toca,
porque solo mira lo que va en un `<CodeTabs>`. Escrito como constante suelta
(``const X = `…` ``) no lo ejecuta nadie; desde el 2026-11-23 el informe lo avisa.
Medido al planear el capítulo 6 con un archivo de prueba que traía las dos formas.

El resaltado es **Prism.js 1.29** (`r`, `python`, `visual-basic`); el
pseudocódigo usa una gramática propia registrada en LP-CORE.

### Los ejercicios también van en los cuatro lenguajes

No basta con que la **exposición** tenga `CodeTabs`: si el estudiante lee en VBA
y el ejercicio sigue en pseudocódigo, el material cambia de idioma justo al pasar
de la teoría a la práctica. Los cinco componentes de ejercicio siguen la misma
regla que `CodeTabs` (D4-bis): **cada uno cambia por separado** y todos abren en
la última preferencia guardada, de modo que quien lee en VBA encuentra el
ejercicio en VBA sin volver a elegirlo.

Toda propiedad que contenga **código** admite un objeto `{pseudo, python, r, vba}`:

| Componente | Propiedades por lenguaje |
|---|---|
| `TablaTraza` | `codigo` · y la columna `instruccion` de cada fila |
| `DetectaError` | `lineas`, **`lineaCorrecta`** y, si citan números de línea, **`enunciado` y `explicacion`** |
| `Comparador` | `a.codigo` y `b.codigo` |
| `OrdenaPasos` | `pasos` · y `libres`, si el ejercicio admite más de un orden |
| `Emparejamiento` | `izquierda` (el lado derecho son significados: no cambia) |

Lo que **no** va por lenguaje son los **valores de las variables** en la tabla de
traza: son idénticos en los cuatro, y hacérselo ver al estudiante es justamente
el objetivo del ejercicio.

⚠️ **`lineaCorrecta` debe ser un objeto por lenguaje.** El mismo fallo no está en
la misma línea en los cuatro (VBA añade `Sub` y `Dim`; Python no lleva
declaraciones). En el ejemplo de la plantilla está en la línea 5, 4, 4 y 7
respectivamente. Fijar un número único hace que el ejercicio califique mal al
cambiar de pestaña, y **en silencio**. La comprobación 6 de `verificar.py` existe
por eso.

⚠️ **Y con la clave va el texto.** `enunciado` y `explicacion` admiten el mismo
objeto, y lo necesitan en cuanto citan un número de línea: «el comentario de la
línea 4» es cierto en pseudocódigo y falso en Python, donde la 4 es justamente la
respuesta —el enunciado la regala mientras afirma otra cosa—.

- **Enunciados:** redactarlos **sin citar ningún número**. «El comentario que
  acompaña a la asignación de `tasa`» es cierto en los cuatro y no envejece si
  mañana se retoca el código.
- **Explicaciones:** si deben señalar la línea exacta, van por lenguaje. Ojo
  también con la **sintaxis** que citan: la asignación es `<-` en pseudocódigo y
  R, y `=` en Python y VBA.

La comprobación 8 de `verificar.py` avisa cuando un `DetectaError` multilingüe
tiene un `enunciado` o una `explicacion` fijos que citan «línea N».

**El Paso 3: anticipar la consecuencia.** La taxonomía pide al E3 nombrar el
error y anticipar lo que cuesta. `consecuencias` (cuatro cadenas) y
`consecuenciaCorrecta` (el índice) funcionan como `tipos` y `tipoCorrecto`, y
no van por lenguaje: si la consecuencia cambia de un lenguaje a otro, la opción
correcta lo dice («Python y R se detienen en la primera prueba; VBA informa un
interés de cero sin avisar»). El `impacto` sale al comprobar y hace de
explicación del paso.
- La correcta sale del `impacto`, en pesos cuando el daño es monetario.
- Los distractores salen de confusiones reales —se detiene o sigue en silencio,
  una cifra sacada de leer mal el código, el sentido contrario— y **no
  contradicen el enunciado**: si dice que el programa aprobó, ninguno dice que
  se detuvo.
- Cada cifra se ejecuta contra el código del ejercicio, también las de los
  distractores: ninguno puede resultar cierto en algún lenguaje.

Lo vigilan tres reglas: la 24 exige que todo E3 las traiga, la 17 que la clave
no se delate por el tamaño —también en los `tipos`— y la 16 reparte sus claves
junto con las de los demás ítems.

Usar el ayudante `ins(pseudo, python, r, vba)` para las instrucciones cortas:

```jsx
{ paso: 1, instruccion: ins('capital <- 1000000', 'capital = 1000000',
                            'capital <- 1000000', 'capital = 1000000'),
  capital: '1000000', tasa: '—' }
```

### Resto de convenciones

- **Pseudocódigo** según Joyanes/Cairo: `Inicio/Fin`, `Leer`, `Escribir`,
  `Si…Entonces…Sino…FinSi`, `Segun…FinSegun`, `Mientras…FinMientras`,
  `Para…FinPara`, `Repita…Hasta`. Asignación con `<-`.
- **Pseudocódigo de las rutinas** (capítulo 8). `Funcion Nombre(a, b)` …
  `Retornar valor` … `FinFuncion` para la que devuelve un valor;
  `Procedimiento Nombre(a, b)` … `FinProcedimiento` para la que no devuelve nada,
  que se llama con `Llamar Nombre(a, b)`. Un dato suelto se pasa por valor salvo
  que el parámetro lleve `Ref`; un arreglo entero lleva siempre `Ref`. Las
  rutinas van escritas antes de `Inicio`. Tres más, que aparecieron al escribir
  las secciones 4 y 5 y que el docente aprobó el 2026-12-11:
  - el valor por omisión se escribe en la lista de parámetros, con la flecha:
    `Funcion CuotaFija(capital, tasa, n <- 12)`. Los parámetros con valor por
    omisión van al final;
  - no hay argumentos con nombre ni número variable de argumentos. Donde los
    otros lenguajes los usan, la pestaña de pseudocódigo da los argumentos por
    posición, o la rutina recibe el arreglo y su tamaño:
    `Funcion TotalAbonos(Ref abonos, cuantos)`;
  - la variable global se declara antes de las rutinas: `Global tasa <- 0.015`.

  Un procedimiento con `Ref` que cambia un arreglo no se traduce a R línea por
  línea: en R la función devuelve el vector cambiado y quien llama lo asigna.
  La tabla de la portada del capítulo 8 lleva las mismas convenciones para el
  estudiante.
- **Orden de pestañas fijo:** Pseudocódigo → Python → R → VBA. Pestaña por
  defecto: `pseudo` en los capítulos 1–5, `vba` en los capítulos 6–8.
- **Toda salida documentada debe haberse ejecutado**, no
  supuesto. Python y R se ejecutan; VBA se verifica en Excel real, con
  `ejecutar_vba.py`.
- **Las cifras no se parten entre renglones.** En la prosa, el separador de
  miles es un espacio duro (U+00A0), no uno normal: «1 150 000» no puede quedar
  como «1 150» al final de un renglón y «000» al principio del siguiente. Lo
  mismo el espacio antes del % («1,8 %») y los del producto de la notación
  científica («7,5 × 10⁻⁸»). En el código no: allí sobra, y en una línea que el
  estudiante copia es un error de sintaxis. No hace falta escribirlo a mano. La
  regla 21 avisa, y `node _plantilla/comprobar_cifras.js --corregir <capítulo>`
  pone los espacios solo en la prosa. Si la cifra está en el `App`, el espacio
  va en `lp-demo.jsx`: corregido solo en el capítulo, lo quita la siguiente
  reestampada, y la regla 23 no lo deja pasar. Se probó el espacio fino
  (U+202F), que es el que recomiendan la RAE y el SI, pero en Montserrat queda
  tan angosto que «20 000 000» se lee «20000000».
- Los ejercicios **no piden escribir programas desde cero**: eso es de los
  talleres. Aquí se lee, se traza, se diagnostica, se compara y se interpreta.
  Lo comprueba la regla 11, que mira **solo los enunciados** —las propiedades
  `enunciado`, `pregunta` y `titulo`, y el cuerpo de `<Reto>`— y no la prosa de
  la exposición: ahí la frase es legítima («en el taller se le pedirá escribir un
  programa que…») y marcarla haría que el verificador mintiera.
- E2, E7 y E8 se construyen con `MCQ` o `Reto` envueltos en
  `<Ejercicio tipo="E7">`, para que el tipo sea visible y contable. Si lo que se
  envuelve es un componente que ya se etiqueta solo (`TablaTraza`,
  `DetectaError`, `Comparador`, `OrdenaPasos`, `Emparejamiento`), la etiqueta
  sale una vez, en su sitio, y dice el tipo del envoltorio. En los demás, la
  etiqueta del envoltorio va a caballo del borde superior de la tarjeta —mitad
  en el margen, mitad en el relleno—, para que ningún enunciado le pase por
  debajo; por eso lo que se envuelve necesita unos 10 px de relleno arriba,
  que `MCQ` y `Reto` tienen de sobra.
- En `MCQ`, cada opción puede llevar su `justificacion`. Al comprobar se muestra
  la de cada opción mal elegida y después la de las correctas. Hasta el
  2026-10-27 solo se veía la de la correcta (H9 del capítulo 4), y por eso las
  de los capítulos 1 a 5 absorben los distractores; ahora ya no hace falta.

### Una pregunta con dos respuestas correctas necesita `multiple: true`

⚠️ En `Quiz` y `MCQ`, la selección es de **opción única salvo que la pregunta
declare `multiple: true`**. Sin esa bandera, elegir una segunda opción
**reemplaza** a la primera, mientras que la calificación sigue exigiendo el
conjunto completo de correctas. El resultado es una pregunta que **no se puede
acertar**: se pinta bien, se responde, y el veredicto es «incorrecto» sin decir
por qué.

```jsx
{
    pregunta: '¿Cuáles de estas afirmaciones son ciertas?',
    multiple: true,                       // ← sin esto, es inacertable
    opciones: [
        { texto: '…', correcta: true },
        { texto: '…', correcta: true },
        …
    ],
}
```

La etiqueta «(selección múltiple)» **la pinta el componente** a partir de la
bandera. Escribirla a mano en el enunciado no arregla nada y la duplica.

Lo comprueba la regla 12, que apareció al responder el cuestionario del capítulo
2 con las diez respuestas buenas y obtener 9. Ninguna comprobación estructural lo
veía, y a simple vista tampoco.

### Una pregunta que se contesta sin leer el capítulo no evalúa nada

Tres formas de regalar la respuesta. Las tres se vieron en este material, y las
tres pasaban en verde antes del 2026-09-28.

**El enunciado la contiene.** Si el enunciado dice «las cinco reglas *son
correctas*, pero una está mal colocada» y tres distractores afirman que hay una
regla defectuosa, solo queda una opción compatible con su propio enunciado. Se
acierta por concordancia gramatical, sin saber qué es una cascada. Léase cada
distractor preguntando *¿lo descarta el enunciado por sí solo?*: si la respuesta
es sí en todos menos uno, la pregunta no mide nada.

**La clave es la más larga.** Sale del oficio —se redacta primero la buena, con
sus matices, y después tres frases cortas—. Lo vigila la regla 17, con dos
varas. El arreglo es **alargar los distractores**, no acortar la clave: la clave
necesita sus matices.

**Ya se respondió antes.** El cuestionario final es integrador, no un repaso:
repetir un ejercicio de sección mide memoria de la respuesta. Lo vigila la
regla 18. Ojo con el arreglo fácil: la primera vez que apareció se «resolvió»
reescribiendo la clave, lo justo para que la comparación de cadenas dejara de
verlo —y las otras tres opciones siguieron siendo las mismas, y la clave nueva
pasó a repetir el enunciado—. Si una pregunta está repetida, se **cambia la
pregunta**; reescribirla no la vuelve nueva.

Y una cuarta, que no vigila nadie: **un distractor que nadie marca** deja el
ítem en tres opciones útiles. «Es ambigua y produce un error de sintaxis» no la
elige ni quien no sabe. Un buen distractor es una creencia que alguien tiene de
verdad —«las dos agrupaciones dan lo mismo», «`AndAlso` existe en VBA»—, y por
eso enseña algo cuando se descarta.

Y una quinta: **la clave trae su propia cuenta.**
`'13 (8 + 4 + 0 + 1 = 13)'` contra un `'11'` pelado se acierta sin saber binario:
es la única opción que muestra su razonamiento, y la aritmética cuadra. No se
arregla quitándole la cuenta a la clave sino dándole a cada distractor **la suya,
la equivocada**: `'11 (1 + 2 + 0 + 8 = 11)'` son los pesos leídos al revés, y
descartarlo obliga a saber por qué lado empiezan. La regla 17 lo ve casi
siempre, porque la cuenta hace de la clave la más larga: entre opciones cortas
avisa cuando la clave le saca 8 caracteres al distractor más largo. No lo ve si
un distractor mide lo mismo sin cuenta —`'1101 (es el mismo número)'`—: ahí no
delata el tamaño sino que solo la clave razona, y eso hay que mirarlo leyendo.

Y cada pregunta del cuestionario final **dice de qué sección es**, con
`seccion: 'capN'`. Es lo que deja a la regla 19 comprobar que ninguna sección se
quede sin preguntar. Sin etiquetas la regla no puede comprobar nada, y lo dice
con un aviso, no con un fallo: no es que esté mal, es que no se miró. Hasta el
2026-09-28 callaba, y así estuvieron el 1, el 2 y el 3 sin que nada lo dijera;
al declararlo, el 1 resultó no tener ninguna pregunta de su sección 4. Solo el
cuestionario final: los minicuestionarios de sección no se etiquetan.

## Catálogo de componentes

| Componente | Uso |
|---|---|
| `Motivacion` | **Apertura obligatoria de cada sección** (escena + gancho) |
| `CodeBlock` | Bloque de un lenguaje. `plegable={false}` dentro de ejercicios |
| `CodeTabs` | Código en 4 lenguajes; pestaña **propia de cada bloque**, con la última preferencia recordada |
| `Box` · `CalloutPro` | Avisos (`info`, `tip`, `warn`, `danger`) y destacados |
| `Eq` · `Termino` | Fórmula destacada · término con definición emergente |
| `Pipeline` · `Timeline` · `Tabs` · `Accordion` | Estructuras de contenido |
| `ChartFrame` + `usePlotly` | Gráficas interactivas. `descripcion` es lo que oye un lector de pantalla (sin ella, el pie). `fuente` dice de dónde salen los datos |
| `Cita` · `Referencias` | Cita autor-año con enlace a su entrada · la lista, al final de la última lección |
| `ParaProfundizar` | Lecturas recomendadas que el capítulo no cita (`k="a; b"`), después de `Referencias` |
| `Fuente` · `Ilustrativo` | Procedencia de una tabla o figura (`k`, `propia` o `ilustrativo`) · nota de cifras ilustrativas |
| `Trazador` | Traza guiada, instrucción por instrucción. Es exposición: no califica y no cuenta en la cuota |
| `TablaTraza` | **E1** prueba de escritorio |
| `DetectaError` | **E3** ubicar la línea + clasificar el error + anticipar la consecuencia |
| `Comparador` | **E4** dos versiones lado a lado + veredicto |
| `OrdenaPasos` | **E5** reconstruir la secuencia |
| `Emparejamiento` | **E6** relacionar representaciones |
| `MCQ` · `Quiz` · `Reto` | **E2/E7/E8** y cuestionario integrador |

`TablaTraza` compara con tolerancia: acepta `—`, `-` o vacío como «sin valor»,
ignora las tildes (`sí` y `si` son la misma respuesta; la ñ cuenta), y normaliza
separador de miles y coma decimal (`20.000`, `20000` y `20000,00` se consideran
iguales). Desde el 2026-10-27 lee también la coma de miles de Python
(`1,350,000`), y una respuesta ambigua como `1.250` vale por cualquiera de sus
dos lecturas; la clave tiene siempre una sola.

`OrdenaPasos` desordena cada ejercicio, y cada lenguaje, con una permutación
sembrada con el texto de sus pasos: no cambia entre visitas, no deja ningún paso
en su sitio ni dos seguidos en orden. La de antes era el mismo patrón en todos
(L1). Los pasos conservan su sangría, y se califica por texto: dos pasos
idénticos intercambiados cuentan como bien.

Sin más, `OrdenaPasos` acepta **un solo orden**. Si el algoritmo tiene pasos que
no dependen unos de otros —dos lecturas, dos cálculos independientes—, hay que
declararlos en `libres`: grupos de posiciones (desde 0) del orden canónico que
pueden intercambiarse entre sí, por lenguaje como `pasos`:

```jsx
<OrdenaPasos pasos={PASOS} libres={{ pseudo: [[1, 2], [3, 4]], python: [[0, 1, 2, 3], [4, 5]] }} />
```

Un grupo mal escrito (una posición fuera de rango, o en dos grupos) sale por
`console.error`, y la sonda de navegador lo cuenta como error. Lo que ninguna
regla puede saber es si a un ejercicio le **falta** `libres`: eso lo ve quien lo
resuelve de otra manera válida.

`libres` solo expresa grupos de posiciones que se barajan entre sí. No expresa un
orden parcial —una lectura que podría ir después de un cálculo que no la usa— ni
el intercambio de bloques de dos líneas, como los casos de un `Segun`. Lo que
queda fuera se cierra en el **enunciado**, con una convención dicha en voz alta
(«las lecturas van antes de los cálculos», «la vuelta se cuenta al final del
cuerpo», «los casos, en orden alfabético»). La regla de autoría es esa: todo
orden que dé el mismo resultado, o lo acepta `libres` o lo excluye una frase del
enunciado.

Los ocho ejercicios de los capítulos 1 a 5 se revisaron así el 2026-11-15. La
prueba fue ejecutar la versión de Python de cada uno en todos los órdenes
posibles y comparar salida y variables con el orden canónico: ningún orden
aceptado cambia el resultado, y cada orden válido que el ejercicio rechaza
incumple una convención escrita en su enunciado. Es una prueba que conviene
repetir al escribir un `OrdenaPasos` nuevo; no está en `verificar.py`.

Una variable del `Trazador` con `efimera: true` vale solo en el paso que la
escribe, sin arrastrarse a los siguientes. Es para las condiciones evaluadas:
`{ clave: 'cond', titulo: 'saldo > 0', efimera: true }`.

**`localStorage`, nunca directo.** El contenido de un capítulo guarda y lee con
`leerGuardado(clave)` y `guardar(clave, valor)` de LP-CORE, que no lanzan cuando
el navegador no da almacenamiento. Lo vigila la regla 22.

**`not-prose` solo vale a medias.** Es del plugin Typography, que no se carga. El
CSS del `head` lo respeta en títulos y tablas, y nada más: los componentes que
lo declaran se ajustaron con los márgenes, el interlineado y las viñetas de
`.prose-lp`, y hacerlo valer del todo cambiaba cientos de medidas en los cinco
capítulos (se midió el 2026-10-27).

**El techo del `Trazador`.** Pinta un botón y una fila de historial por paso.
Medido en el capítulo 5, 33 pasos aún caben a 375 px: los botones ocupan cuatro
filas y no sale nada de la pantalla. Lo que crece es el alto, que con el
historial completo llega a unos 4 000 px. Una traza guiada da **tres vueltas
como mucho**. Una tabla de cientos de filas no es un `Trazador` largo: es un
componente propio del capítulo, como `AmortizacionPasoAPaso`.

**`Salir` se pinta como palabra clave** desde el 2026-10-27. El capítulo 2 lo
usa; del 5 en adelante no se usa. La salida de un ciclo va en su condición, que
es además lo que se enseña: un ciclo que sale a mitad del cuerpo esconde cuándo
para.
