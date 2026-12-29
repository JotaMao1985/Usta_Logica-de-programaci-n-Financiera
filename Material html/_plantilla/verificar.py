#!/usr/bin/env python3
"""
Verificador estructural de los capítulos de Lógica de Programación Financiera.

Comprueba dos cosas una sola vez —la 13 sobre la plantilla y la 29 sobre
`_fuentes/referencias.json`— y treinta y dos sobre cada archivo HTML de capítulo:

  1. DERIVA — que el bloque LP-CORE (la librería de componentes) sea
     byte a byte idéntico al de `_plantilla/lp-base.html`.
  2. CUOTA DE EJERCICIOS — que se cumpla la taxonomía E1..E8 acordada,
     con E1, E3 y E7 obligatorios.
  3. COMPONENTES SIN DEFINIR — que todo componente usado en el JSX exista.
  4. CODETABS COMPLETOS — que cada bloque de código traiga los cuatro
     lenguajes: pseudo, python, r, vba.
  5. MOTIVACIÓN — que cada sección del `curriculum` abra con <Motivacion>.
  6. EJERCICIOS MULTILINGÜES — que un ejercicio presentado en varios lenguajes
     los traiga los cuatro, y que `DetectaError` no use una `lineaCorrecta`
     fija cuando sus líneas cambian con el lenguaje.
  7. SALIDA — que vaya dentro del bloque y con el prefijo de su lenguaje
     (`//>` pseudocódigo · `#>` Python y R · `'>` VBA), y que no sobreviva
     ninguna propiedad `salidas={...}` del panel separado anterior.
  8. TEXTO POR LENGUAJE — que un `DetectaError` cuyas `lineas` cambian con el
     lenguaje no cite «la línea N» en un `enunciado` o una `explicacion` fijos.
     Es la regla 6 aplicada a la prosa: se arregló la clave y se dejó el texto.
  9. SALIDAS EJECUTADAS — que la salida declarada tras `#>` sea la que el código
     produce de verdad. Vive en `ejecutar_salidas.py` porque corre procesos y
     tarda; se pide con `--con-salidas`.
 10. CONTRASTE — que ningún color de la paleta por debajo de 3,0:1 sobre el
     fondo de la página se use como color de texto sin querer.
 11. ENUNCIADOS — que ningún ejercicio pida escribir un programa desde cero:
     está excluido por diseño de la taxonomía; eso es de los talleres.
 12. PREGUNTAS IMPOSIBLES — que ninguna pregunta con más de una respuesta
     correcta olvide `multiple: true`. Sin esa bandera la selección es de
     opción única —la segunda elección reemplaza a la primera— mientras la
     calificación sigue exigiendo el conjunto completo, así que la pregunta
     no se puede acertar. Se ve como un «incorrecto» que no explica nada.
 13. PLANTILLA AL DÍA — que `lp-base.html` sea lo que `ensamblar.py` produciría
     ahora con sus fuentes. Es el eslabón que le faltaba a la regla 1: sin ella,
     editar `lp-core-extra.jsx` y olvidar el ensamblado deja los capítulos
     coincidiendo con una plantilla vieja, y las doce reglas en verde mientras
     el material corre la librería anterior. Se comprueba una sola vez, antes
     que las demás, y aborta si falla.
 14. CLAVE PREVISIBLE EN UN `Quiz` — que una tanda de preguntas no tenga todas
     las claves en la misma letra.
 15. JSX COMPILA — que el bloque `text/babel` pase por Babel. Vive en
     `comprobar_jsx.js`. Nació de romper el capítulo 4 dos veces seguidas con
     las catorce reglas anteriores en verde: una comilla invertida dentro de un
     `template literal` y un comentario JSX puesto como hermano de un elemento.
     Las dos dejan el capítulo en blanco y ninguna se ve leyendo el archivo.
 16. CLAVE PREVISIBLE EN EL CAPÍTULO — que las claves de TODOS los ejercicios
     —no solo las del `Quiz`— no se concentren en una letra ni formen rachas.
     La regla 14 exige casi unanimidad y solo mira el `Quiz`; el capítulo 4
     llegó a la auditoría con 14 de 18 claves en la «b» y pasaba en verde.
 17. CLAVE MÁS LARGA — que la opción correcta no se delate por el tamaño. Con
     dos varas: el doble que el distractor más largo, o —siendo la más larga de
     todas— vez y media la media de los suyos. Si alguna opción es corta
     (cifras, «RAM»), le tiene que sacar además 8 caracteres al más largo.
     Mira también los `tipos` y las `consecuencias` de los `DetectaError`.
 18. PREGUNTA REPETIDA — que el cuestionario final no vuelva a plantear un
     ejercicio ya respondido, ni copiando una opción —también con un prefijo
     delante— ni reescribiéndola: si dos o más opciones dicen lo que decía un
     ejercicio anterior, lo repetido es la pregunta.
 19. COBERTURA DEL CUESTIONARIO — que el `Quiz` final —el último del capítulo—
     toque todas las secciones del `curriculum`, y solo esas. Se comprueba
     solo si las preguntas lo declaran con `seccion: 'capN'`: a qué sección
     pertenece una pregunta no se puede adivinar leyéndola, y adivinarlo mal
     sería peor que no comprobarlo. Si no declara ninguna, avisa de que no
     se comprobó.
 20. HEAD AL DÍA — que el `head` del capítulo sea el del capítulo 1, salvo el
     `<title>` y la descripción. `ensamblar.py` lo lee del 1 y `migrar.py` no
     lo estampa, así que un cambio de CSS o de librerías en el `head` solo
     llega a los demás capítulos si alguien lo copia; sin esta regla, olvidarlo
     daba verde.
 21. CIFRAS PARTIBLES — que ninguna cifra de la prosa se pueda partir entre dos
     renglones: el separador de miles, el espacio antes del % y el de
     «× 10ⁿ» son espacios duros (U+00A0). Vive en `comprobar_cifras.js`,
     porque distinguir la prosa del código necesita el analizador de Babel;
     el mismo guion, con `--corregir`, pone los espacios. Nació de una celda
     del capítulo 5 que mostró «1 150» en un renglón y «000» en el siguiente.
 22. ALMACENAMIENTO PROTEGIDO — que el contenido del capítulo no toque
     `localStorage` ni `sessionStorage` directamente, sino con `leerGuardado` y
     `guardar` de LP-CORE. Sin almacenamiento (ventana privada, política del
     navegador, URL `data:`) leerlo lanza, y una lectura en un `useState`
     dejaba el capítulo en blanco (H16 del capítulo 5).
 23. APP AL DÍA — que el `App` del capítulo sea byte a byte el de
     `lp-base.html`. `migrar.py` lo estampa igual que LP-CORE, pero solo LP-CORE
     tenía regla: un cambio hecho en el capítulo pasaba en verde y la siguiente
     reestampada lo deshacía. Le pasó al espacio duro de «{progreso} %», que se
     corrigió en los cinco capítulos y no en `lp-demo.jsx`.
 24. E3 COMPLETO — que todo `DetectaError` pida anticipar la consecuencia:
     `consecuencias` con tres opciones o más y una `consecuenciaCorrecta` que
     señale una de ellas. La taxonomía lo pide desde el principio y el
     componente solo mostraba el `impacto`; ahora tiene un Paso 3, pero sin
     `consecuencias` se queda en dos pasos en vez de romperse, y sin esta
     regla un E3 a medias daba verde.
 25. COTEJO DEL PSEUDOCÓDIGO — que las salidas `//>` de un bloque digan lo
     mismo que las `#>` de Python del mismo bloque. El pseudocódigo no se
     ejecuta y nada miraba sus salidas; las de Python las ejecuta la regla 9.
     Es un AVISO, no una falla. VBA queda fuera: imprime distinto a propósito
     (el espacio del signo y las zonas de 14 columnas de `Debug.Print`), y lo
     coteja `ejecutar_vba.py` en Excel.
 26. CLAVE CITADA EXISTE — que toda clave de `<Cita k>`, `<Fuente k>`,
     `<ChartFrame fuente>` y `<ParaProfundizar k>` esté escrita como cadena
     literal, esté en `_fuentes/referencias.json` y esté en la isla LP-REFS del
     capítulo, en su lista: las citadas en `entradas` y las recomendadas en
     `profundizar`. Y que ninguna esté citada y recomendada a la vez. Una clave
     mal escrita no rompe nada: el componente pinta un chip rojo en medio de un
     párrafo, y eso solo lo ve quien llegue a ese párrafo.
 27. REFERENCIAS EXACTAS — que la isla traiga las entradas que el capítulo
     cita, las que recomienda en `<ParaProfundizar>`, y ninguna más; que, si
     hay citas, haya un único `<Referencias />` y esté en la última lección,
     que es adonde llevan las citas; y que `<ParaProfundizar>`, si lo hay, sea
     uno solo y vaya en esa lección, después de `<Referencias />`. Un capítulo
     que no cita ni recomienda nada y no tiene isla pasa.
 28. BLOQUE AL DÍA — que la isla sea la que `estampar_referencias.py`
     escribiría hoy. Sin pandoc: se recalculan la `huella` (lo que entró: las
     entradas citadas, las recomendadas, el estilo y el idioma) y el `sello`
     (lo que salió), y se exige que los centinelas LP-REFS sean únicos y estén
     después del script Babel. Con `--con-pandoc` se vuelve a formatear y se
     compara entero.
 29. ENTRADA VERIFICABLE — que cada entrada de `referencias.json` tenga autor y
     título, y un DOI, un ISBN o una URL; que la que solo tiene URL traiga la
     fecha de consulta; y que ninguna traiga campos fuera de la lista blanca
     (`abstract`, `note`…): el repositorio es público. Se comprueba una sola
     vez, como la 13, pero no aborta. Lo de la lista blanca, la clave, el orden
     y los repetidos falla siempre; lo demás falla en una entrada que algún
     capítulo cita o recomienda en «Para profundizar», y es un AVISO en una que
     nadie usa todavía.
 30. FIGURA SIN FUENTE — que cada gráfica, tabla o diagrama diga de dónde salen
     sus datos: `fuente` en el `ChartFrame`, o un `<Fuente>` a continuación. Es
     un AVISO. Vive en `comprobar_fuentes.js`, con la 32.
 31. AFIRMACIÓN LEÍDA — que cada par clave–localizador que el capítulo cita
     tenga su fila en `_fuentes/afirmaciones/NN.yaml`, con quién leyó el pasaje,
     cuándo y por qué medio; y que el `ancla` de cada fila —un trozo literal del
     texto— siga en el capítulo. Una cita dice «esto lo afirma esa fuente, en
     ese lugar»: la fila es la constancia de que alguien fue a mirarlo, y el
     ancla, de que el texto que se respaldó sigue siendo el que se publica. Un
     `loc` vacío es válido: se cita la obra entera. Que el capítulo ya no cite
     lo que respalda una fila es un AVISO. Una obra de `<ParaProfundizar>` no
     necesita fila: recomendarla no es atribuirle nada.
     Una fila con `respaldo: "imagen"` se cotejó contra un dibujo de la fuente,
     no contra un pasaje: sirve para la procedencia de una figura (`<Fuente>`) y
     FALLA si un `<Cita>` se apoya en ella. Probada el 2026-11-14 sobre copias
     de `_fuentes/`: marcar como imagen la fila de una frase falla; un valor que
     no sea `texto` ni `imagen` falla; y `registrar_afirmaciones.py` se niega a
     escribir una nota de imagen sin `cotejado_por`.
 32. ENTIDAD O NORMA SIN CITA — que el texto no nombre una entidad (la
     Superintendencia, el Banco de la República…) o una norma (una ley, una
     circular, un estándar) sin citarla ni declararla ilustrativa. Es un AVISO:
     nombrarla no siempre es afirmar algo de ella, y eso no lo decide una regla.
 33. TRAZA O COMPARADOR CON SALIDA — que el código que reciben `TablaTraza`
     (`codigo`) y `Comparador` (`a.codigo`, `b.codigo`) no traiga líneas de
     salida (`//>`, `#>`, `'>`). En una traza, la salida final es la última
     fila que el estudiante debe llenar; en un comparador, lo que escribe cada
     versión suele ser justo lo que se pregunta. Es un AVISO: un comparador
     puede mostrar la salida a propósito, y entonces se indulta con
     `salida-ok` y la razón en la línea del componente o en la anterior. Nació en el capítulo 7,
     al mirarlo en el teléfono: tres trazas y un comparador mostraban su
     respuesta con las treinta y dos reglas en verde.

Uso:
    python3 _plantilla/verificar.py                 # todos los capítulos
    python3 _plantilla/verificar.py 03_LPF_*.html   # archivos concretos
    python3 _plantilla/verificar.py --sin-cuota     # omite la regla 2
                                                    # (útil en capítulos a medias)
    python3 _plantilla/verificar.py --con-salidas   # añade la regla 9 (lenta)
    python3 _plantilla/verificar.py --con-pandoc    # la 28 vuelve a formatear
    python3 _plantilla/verificar.py --fuentes DIR   # otra carpeta de fuentes, con
                                                    # su referencias.json (pruebas)

Las reglas 15 y 21 necesitan Node con @babel/core y @babel/preset-react instalados en
global (`npm i -g @babel/core @babel/preset-react`). Si faltan, avisa en vez de
fallar: no es lo mismo «está mal» que «no se pudo comprobar».

Devuelve 0 si todo pasa, 1 si algo falla y 2 si se le pasó una opción que no
existe: una opción mal escrita no puede darse por atendida.
 34. TH SIN SCOPE — que cada `<th>` diga si es encabezado de columna o de
     fila.
"""

import hashlib
import re
import subprocess
import sys
from itertools import zip_longest
from pathlib import Path

try:
    import ejecutar_salidas
    import ensamblar
    import fuentes
    import migrar
except ImportError:  # se ejecuta desde otro directorio
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import ejecutar_salidas
    import ensamblar
    import fuentes
    import migrar

AQUI = Path(__file__).resolve().parent
MATERIAL = AQUI.parent
BASE = AQUI / "lp-base.html"

MARCA_INICIO = "/* === LP-CORE INICIO"
MARCA_FIN = "/* === LP-CORE FIN === */"

# Cuota mínima y máxima por tipo de ejercicio (§4 del plan).
CUOTA = {
    "E1": (3, 4),
    "E2": (2, 4),
    "E3": (2, 2),
    "E4": (1, 2),
    "E5": (1, 2),
    "E6": (1, 1),
    "E7": (2, 2),
    "E8": (1, 2),
}
OBLIGATORIOS = ("E1", "E3", "E7")

# Cómo se cuenta cada tipo: componente propio o envoltorio <Ejercicio tipo="...">.
POR_COMPONENTE = {
    "E1": "TablaTraza",
    "E3": "DetectaError",
    "E4": "Comparador",
    "E5": "OrdenaPasos",
    "E6": "Emparejamiento",
}
POR_ENVOLTORIO = ("E2", "E7", "E8")

LENGUAJES = ("pseudo", "python", "r", "vba")

# Etiquetas que no son componentes React definidos por nosotros.
IGNORAR = {"React", "ReactDOM", "Fragment", "Math", "Object", "JSON", "Array",
           "Number", "String", "Boolean", "Promise", "Set", "Map", "Date"}

ROJO, VERDE, AMAR, GRIS, FIN = "\033[31m", "\033[32m", "\033[33m", "\033[90m", "\033[0m"


def bloque_core(texto, ruta):
    i = texto.find(MARCA_INICIO)
    j = texto.find(MARCA_FIN)
    if i == -1 or j == -1:
        return None, f"no se encontraron los centinelas LP-CORE en {ruta.name}"
    return texto[i:j + len(MARCA_FIN)], None


def cuerpo_capitulo(texto):
    """Todo lo que va DESPUÉS de LP-CORE: el contenido propio del capítulo."""
    j = texto.find(MARCA_FIN)
    return texto[j:] if j != -1 else texto


def contar_ejercicios(cuerpo):
    conteo = {}
    for tipo, comp in POR_COMPONENTE.items():
        conteo[tipo] = len(re.findall(r"<" + comp + r"[\s/>]", cuerpo))
    for tipo in POR_ENVOLTORIO:
        conteo[tipo] = len(re.findall(r'<Ejercicio\s+tipo="' + tipo + r'"', cuerpo))
    return conteo


def componentes_sin_definir(texto, cuerpo):
    usados = set(re.findall(r"<([A-Z][A-Za-z0-9_]*)[\s/>]", cuerpo))
    definidos = set(re.findall(r"const\s+([A-Z][A-Za-z0-9_]*)\s*=", texto))
    definidos |= set(re.findall(r"^\s{12}([A-Z][A-Za-z0-9_]*):\s*\(", texto, re.M))  # Icons
    return sorted(usados - definidos - IGNORAR)


def secciones_sin_motivacion(cuerpo):
    """Toda sección debe abrir con <Motivacion>: es la convención del curso.

    Se leen los componentes declarados en `curriculum` y, para cada uno, se
    comprueba que el primer componente de su cuerpo sea Motivacion (el <div
    className="prose-lp"> envolvente no cuenta: empieza en minúscula).
    """
    m = re.search(r"const\s+curriculum\s*=\s*\[(.*?)\n\s*\];", cuerpo, re.S)
    if not m:
        return ["no se encontró el arreglo `curriculum`"]

    fallos = []
    for comp in re.findall(r"component:\s*([A-Za-z0-9_]+)", m.group(1)):
        d = re.search(r"const\s+" + comp + r"\s*=\s*\(\s*\)\s*=>\s*\(", cuerpo)
        if not d:
            fallos.append(f"{comp}: no se encontró su definición")
            continue
        primero = re.search(r"<([A-Z][A-Za-z0-9_]*)", cuerpo[d.end():d.end() + 3000])
        if not primero:
            fallos.append(f"{comp}: no contiene ningún componente")
        elif primero.group(1) != "Motivacion":
            fallos.append(f"{comp}: abre con <{primero.group(1)}> y debería abrir con <Motivacion>")
    return fallos


def bloques_de(cuerpo, componente):
    """Devuelve el texto de cada `<Componente ... />` del cuerpo."""
    return [b for _i, b in bloques_con_posicion(cuerpo, componente)]


def bloques_con_posicion(cuerpo, componente):
    """(inicio, texto) de cada `<Componente ... />` del cuerpo.

    No se puede usar una expresión regular perezosa hasta `/>`: un fragmento
    JSX (`enunciado={<>...</>}`) termina en `</>`, que contiene `/>`, y el
    bloque se cortaría a los pocos caracteres. Se recorre el texto llevando
    la cuenta de las llaves y se corta en el primer `/>` o `>` que esté
    FUERA de cualquier expresión `{...}`.
    """
    salida = []
    for m in re.finditer("<" + componente + r"[\s/>]", cuerpo):
        i = m.start()
        prof, j, n = 0, i, len(cuerpo)
        while j < n - 1:
            c = cuerpo[j]
            if c == "{":
                prof += 1
            elif c == "}":
                prof -= 1
            elif prof == 0 and c == "/" and cuerpo[j + 1] == ">":
                j += 2
                break
            elif prof == 0 and c == ">" and j > i:
                j += 1
                break
            j += 1
        salida.append((i, cuerpo[i:j]))
    return salida


def mapa_de_lenguajes(texto, nombre):
    """¿La constante `nombre` es un objeto {pseudo, python, r, vba}?

    Devuelve la lista de lenguajes presentes, o None si no es un mapa.
    """
    m = re.search(r"const\s+" + nombre + r"\s*=\s*\{", texto)
    if not m:
        return None
    resto = texto[m.end():]
    cierre = re.search(r"\n\s{0,12}\};", resto)
    trozo = resto[:cierre.start()] if cierre else resto[:8000]
    presentes = [l for l in LENGUAJES if re.search(r"\n\s+" + l + r":", trozo)]
    return presentes if presentes else None


def ejercicios_multilingues_mal(texto, cuerpo):
    """Coherencia de los ejercicios que se presentan en varios lenguajes.

    El fallo grave es un `DetectaError` con `lineas` multilingüe y una
    `lineaCorrecta` fija: el mismo error NO está en la misma línea en los
    cuatro lenguajes, así que el ejercicio calificaría mal al cambiar de
    pestaña, y sin avisar de nada.
    """
    fallos = []

    for bloque in bloques_de(cuerpo, "DetectaError"):
        m_l = re.search(r"lineas=\{([A-Za-z0-9_]+)\}", bloque)
        m_c = re.search(r"lineaCorrecta=\{([A-Za-z0-9_]+)\}", bloque)
        if not m_l:
            continue
        idiomas = mapa_de_lenguajes(texto, m_l.group(1))
        if not idiomas:
            continue
        faltan = [l for l in LENGUAJES if l not in idiomas]
        if faltan:
            fallos.append(f"DetectaError · {m_l.group(1)}: faltan {', '.join(faltan)}")
        if not m_c:
            fallos.append(
                "DetectaError · `lineas` es multilingüe pero `lineaCorrecta` es un "
                "número fijo: calificaría mal al cambiar de pestaña")
            continue
        idiomas_c = mapa_de_lenguajes(texto, m_c.group(1))
        if idiomas_c is None:
            fallos.append(
                f"DetectaError · `lineaCorrecta` apunta a {m_c.group(1)}, que no es "
                "un objeto por lenguaje")
        else:
            faltan_c = [l for l in idiomas if l not in idiomas_c]
            if faltan_c:
                fallos.append(f"DetectaError · {m_c.group(1)}: faltan {', '.join(faltan_c)}")

    # `Trazador` no es un ejercicio y no entra en la cuota, pero su `codigo` se
    # presenta en pestañas igual que el de `TablaTraza`: un mapa al que le falte
    # un lenguaje deja la pestaña vacía sin avisar de nada.
    for comp, prop in (("TablaTraza", "codigo"), ("OrdenaPasos", "pasos"),
                       ("Emparejamiento", "izquierda"), ("Comparador", "codigo"),
                       ("Trazador", "codigo")):
        for bloque in bloques_de(cuerpo, comp):
            for nombre in re.findall(prop + r"\s*[:=]\s*\{?([A-Za-z0-9_]+)\}?", bloque):
                idiomas = mapa_de_lenguajes(texto, nombre)
                if idiomas:
                    faltan = [l for l in LENGUAJES if l not in idiomas]
                    if faltan:
                        fallos.append(f"{comp} · {nombre}: faltan {', '.join(faltan)}")
    return fallos


def valor_de_prop(bloque, nombre):
    """Texto crudo del valor de `nombre=` dentro de un bloque JSX.

    Devuelve el interior de `{...}` con las llaves equilibradas —hace falta:
    `enunciado={<>…</>}` lleva llaves anidadas— o el interior de las comillas
    si el valor es una cadena. `None` si la propiedad no aparece.
    """
    m = re.search(r"\b" + nombre + r"\s*=\s*", bloque)
    if not m:
        return None
    i = m.end()
    if i >= len(bloque):
        return None
    if bloque[i] in "\"'":
        cierre = bloque.find(bloque[i], i + 1)
        return bloque[i + 1:cierre] if cierre != -1 else bloque[i + 1:]
    if bloque[i] != "{":
        return None
    prof = 0
    for j in range(i, len(bloque)):
        if bloque[j] == "{":
            prof += 1
        elif bloque[j] == "}":
            prof -= 1
            if prof == 0:
                return bloque[i + 1:j]
    return bloque[i + 1:]


# `<strong>línea 5</strong>`, «la línea 4», «las líneas 3 y 4»: el número puede
# venir envuelto en etiquetas, así que se quitan antes de buscar.
CITA_LINEA = re.compile(r"l[ií]neas?\s+\d+", re.I)


def cita_numero_de_linea(valor):
    return bool(CITA_LINEA.search(re.sub(r"<[^>]*>", " ", valor)))


def prop_por_lenguaje(texto, valor):
    """¿El valor de la propiedad es un objeto {pseudo, python, r, vba}?

    Admite las dos formas de escribirlo: una constante con nombre
    (`explicacion={ERROR_EXPLICACION}`) o el objeto literal en el sitio.
    """
    v = valor.strip()
    if re.fullmatch(r"[A-Za-z0-9_]+", v):
        return mapa_de_lenguajes(texto, v) is not None
    if v.startswith("{"):
        return any(re.search(r"[{,]\s*" + l + r"\s*:", v) for l in LENGUAJES)
    return False


def textos_de_detectaerror_mal(texto, cuerpo):
    """El TEXTO de un E3 multilingüe también depende del lenguaje.

    Un `DetectaError` cuyas `lineas` cambian con el lenguaje no puede citar un
    número de línea en un `enunciado` o una `explicacion` fijos: «el comentario
    de la línea 4» es cierto en pseudocódigo y falso en Python, donde la 4 es
    justamente la respuesta —el enunciado la regala mientras afirma otra cosa—.

    Es el mismo fallo silencioso que motivó la comprobación 6, pero en la prosa
    en vez de en la clave: se arregló `lineaCorrecta` y se dejó el texto fijo.
    Lo más robusto es redactar sin citar números; si hay que citarlos, la
    propiedad va por lenguaje.
    """
    fallos = []
    for bloque in bloques_de(cuerpo, "DetectaError"):
        m_l = re.search(r"lineas=\{([A-Za-z0-9_]+)\}", bloque)
        if not m_l or not mapa_de_lenguajes(texto, m_l.group(1)):
            continue
        for prop in ("enunciado", "explicacion"):
            valor = valor_de_prop(bloque, prop)
            if valor is None or prop_por_lenguaje(texto, valor):
                continue
            if cita_numero_de_linea(valor):
                fallos.append(
                    f"DetectaError · `{prop}` cita un número de línea y no es un "
                    f"objeto por lenguaje; como `lineas` sí lo es, ese número "
                    f"solo es cierto en uno de los cuatro")
    return fallos


PREFIJO_SALIDA = {"pseudo": "//>", "python": "#>", "r": "#>", "vba": "'>"}


def salida_mal_puesta(cuerpo):
    """La salida va DENTRO del bloque, con el prefijo de su lenguaje.

    Dos fallos que se cuelan solos:
      · sobrevive la antigua propiedad `salidas={...}` de un panel aparte;
      · una línea de salida lleva el prefijo de OTRO lenguaje —copiar y pegar
        entre variantes es justo como pasa—, y entonces no se resalta como
        salida ni es comentario válido en ese lenguaje.
    """
    fallos = []
    if re.search(r"\bsalidas=\{", cuerpo):
        fallos.append("sobrevive una propiedad `salidas={...}`: la salida va dentro del bloque")

    # El `\n` final va en un lookahead: si se consume, el bloque siguiente se
    # queda sin el `\n` que necesita para empezar y solo se ve uno de cada dos.
    for m in re.finditer(r"\n            (pseudo|python|r|vba): `(.*?)`,(?=\n)", cuerpo, re.S):
        lang, codigo = m.group(1), m.group(2)
        propio = PREFIJO_SALIDA[lang]
        ajenos = {p for l, p in PREFIJO_SALIDA.items() if p != propio}
        for linea in codigo.split("\n"):
            s = linea.strip()
            for aj in ajenos:
                if s.startswith(aj) and not s.startswith(propio):
                    fallos.append(
                        f"bloque `{lang}`: la línea «{s[:34]}» usa el prefijo de otro "
                        f"lenguaje; en {lang} debe ser `{propio}`")
                    break
    return fallos


def codetabs_incompletos(texto, cuerpo):
    fallos = []
    for nombre in re.findall(r"<CodeTabs[\s\S]{0,400}?bloques=\{([A-Za-z0-9_]+)\}", cuerpo):
        m = re.search(r"const\s+" + nombre + r"\s*=\s*\{", texto)
        if not m:
            fallos.append(f"{nombre}: no se encontró su definición")
            continue
        # Trozo hasta el cierre del objeto, a nivel de indentación de la declaración.
        resto = texto[m.end():]
        cierre = re.search(r"\n\s{0,12}\};", resto)
        trozo = resto[:cierre.start()] if cierre else resto[:6000]
        faltan = [l for l in LENGUAJES if not re.search(r"\n\s+" + l + r":", trozo)]
        if faltan:
            fallos.append(f"{nombre}: faltan {', '.join(faltan)}")
    return fallos


# ---------------------------------------------------------------- 10 · color

MINIMO_WCAG = 3.0          # texto grande; el texto normal exige 4,5:1
FONDO_SUPUESTO = "#F8FAFC"

# Un uso ya revisado se calla escribiendo `contraste-ok` en su línea o en la
# anterior. Sin esa válvula, el aviso del `text-gold` legítimo de la barra
# lateral saldría en cada ejecución para siempre, y un aviso que siempre está
# ahí deja de leerse: la comprobación se volvería decorativa.
INDULTO = "contraste-ok"


def _luminancia(hexa):
    def canal(v):
        v /= 255
        return v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    r, g, b = (int(hexa[i:i + 2], 16) for i in (1, 3, 5))
    return 0.2126 * canal(r) + 0.7152 * canal(g) + 0.0722 * canal(b)


def razon_contraste(uno, otro):
    a, b = _luminancia(uno), _luminancia(otro)
    return (max(a, b) + 0.05) / (min(a, b) + 0.05)


def paleta_de(texto):
    """{nombre: '#RRGGBB'} de la configuración de Tailwind del head."""
    m = re.search(r"colors:\s*\{(.*?)\n\s*\}", texto, re.S)
    if not m:
        return {}
    return {n: h.upper() for n, h in re.findall(r"(\w+):\s*'(#[0-9A-Fa-f]{6})'", m.group(1))}


def linea_de(texto, pos):
    return texto.count("\n", 0, pos) + 1


def indultado(texto, pos):
    fin = texto.find("\n", pos)
    ini = texto.rfind("\n", 0, texto.rfind("\n", 0, pos))
    return INDULTO in texto[max(ini, 0):fin if fin != -1 else len(texto)]


def zona_jsx(texto):
    """(fragmento, desplazamiento) del JSX, dejando fuera el CSS del head.

    No vale reutilizar `cuerpo_capitulo` por dos motivos opuestos. Por abajo se
    queda corto: en un capítulo todavía sin centinelas devuelve el archivo
    entero, y entonces se miden los colores de Prism —que van sobre el fondo
    oscuro de los bloques de código— contra el fondo claro de la página; todos
    incumplirían, ninguno sería un defecto. Por arriba se pasa: empieza en
    `LP-CORE FIN`, así que la librería no la auditaría nadie nunca.

    Se empieza, entonces, donde empieza el JSX y no antes.
    """
    i = texto.find('<script type="text/babel">')
    return (texto[i:], i) if i != -1 else (texto, 0)


def es_icono(texto, pos):
    """¿La clase está en un `<i>`? Un icono no es texto y no le aplica la regla.

    La convención del curso lo dice explícitamente: el lugar del gold es «la
    barra lateral navy y los iconos». Sin esta excepción, el `fa-dumbbell` de
    `Reto` avisaría en los ocho capítulos, y por un uso que está permitido.
    """
    abre = texto.rfind("<", 0, pos)
    return abre != -1 and re.match(r"<i[\s>]", texto[abre:abre + 3]) is not None


def contraste_dudoso(texto, _cuerpo, _desplazamiento):
    """Colores demasiado tenues para ir como texto sobre el fondo de la página.

    Sale como AVISO y no como falla a propósito: `text-gold` es correcto dentro
    de la barra lateral navy e incorrecto sobre `#F8FAFC`. Distinguirlos exige
    saber qué elemento envuelve a cuál, y eso el análisis estático no lo resuelve
    de forma fiable. Un veredicto automático daría confianza falsa; una lista
    corta de sitios a confirmar, no.
    """
    cuerpo, desplazamiento = zona_jsx(texto)
    paleta = paleta_de(texto)
    if not paleta:
        return ["no se encontró la paleta del head: no se pudo medir nada"]
    fondo = paleta.get("bg", FONDO_SUPUESTO)

    avisos = []
    for nombre, hexa in sorted(paleta.items()):
        if nombre in ("bg", "surface"):
            continue
        razon = razon_contraste(hexa, fondo)
        if razon >= MINIMO_WCAG:
            continue
        lineas = [linea_de(texto, desplazamiento + m.start())
                  for m in re.finditer(r"\btext-" + nombre + r"\b", cuerpo)
                  if not indultado(cuerpo, m.start()) and not es_icono(cuerpo, m.start())]
        if lineas:
            avisos.append(
                f"`{nombre}` ({hexa}) da {razon:.2f}:1 sobre {fondo}, por debajo de "
                f"{MINIMO_WCAG}:1. Se usa como texto en la línea "
                f"{', '.join(map(str, lineas))} — confirme que va sobre fondo oscuro "
                f"y marque la línea con «{INDULTO}»")

    # Colores escritos a mano, fuera de la paleta, que sí son inequívocamente
    # texto: `text-[#RRGGBB]` de Tailwind y `color:` de un estilo en línea.
    for m in re.finditer(r"text-\[(#[0-9A-Fa-f]{6})\]|color:\s*'?(#[0-9A-Fa-f]{6})", cuerpo):
        hexa = (m.group(1) or m.group(2)).upper()
        razon = razon_contraste(hexa, fondo)
        if razon < MINIMO_WCAG and not indultado(cuerpo, m.start()):
            avisos.append(
                f"{hexa} da {razon:.2f}:1 sobre {fondo} y se usa como color de texto "
                f"en la línea {linea_de(texto, desplazamiento + m.start())}")
    return avisos


# ----------------------------------------------------------- 11 · enunciados

PIDE_PROGRAMA = re.compile(
    r"\b(?P<verbo>escrib\w+|redact\w+|cree|creen|implement\w+|desarroll\w+|codifiqu\w+"
    r"|construy\w+|elabor\w+|program(?:e|en))"
    r"\s+(?:un|una|el|la|los|las|su|sus)?\s*"
    r"(?:programas?|funci[oó]n|funciones|algoritmos?|scripts?|macros?"
    r"|procedimientos?|subrutinas?)\b",
    re.I)

# «¿Qué escribe el programa?» no encarga nada: pregunta por lo que imprime, y el
# programa es el sujeto. Solo «escribir» tiene los dos sentidos, y se distingue
# del encargo por dos cosas a la vez:
#   · el verbo va en tercera persona del indicativo: «escribe», «escriben»,
#     «escribió», «escribirá»;
#   · un interrogativo o un relativo va justo antes, a dos palabras como mucho y
#     sin una conjunción de por medio: «¿qué…?», «¿qué cifra…?», «¿cuántas
#     líneas…?», «lo que…».
# «Escriba un programa que…» no tiene ninguna de las dos. «Escribe un programa
# que…», en tuteo, tiene la primera y no la segunda, y la regla lo sigue cazando.
ESCRIBE_INDICATIVO = re.compile(r"escrib(?:e|en|i[oó]|ieron|ir[aá]n?|ir[ií]an?)", re.I)
PREGUNTA_ANTES = re.compile(
    r"(?:^|[\s¿(«])(?:qu[eé]|cu[aá]nt[oa]s?|cu[aá]l(?:es)?)"
    r"(?:\s+(?!(?:y|e|o|u|ni)\b)\w+){0,2}\s*$", re.I)


def pregunta_por_la_salida(texto, m):
    """True si `m` es «¿Qué escribe el programa?» y no un encargo."""
    return bool(ESCRIBE_INDICATIVO.fullmatch(m.group("verbo"))
                and PREGUNTA_ANTES.search(texto[:m.start()]))


PROPS_ENUNCIADO = ("enunciado", "pregunta", "titulo")


def valores_de(cuerpo, nombre):
    """(posición, valor) de cada `nombre=` del cuerpo, con llaves equilibradas."""
    for m in re.finditer(r"\b" + nombre + r"\s*=\s*", cuerpo):
        i = m.end()
        if i >= len(cuerpo):
            continue
        if cuerpo[i] in "\"'":
            cierre = cuerpo.find(cuerpo[i], i + 1)
            yield i, cuerpo[i + 1:cierre if cierre != -1 else len(cuerpo)]
            continue
        if cuerpo[i] != "{":
            continue
        prof = 0
        for j in range(i, len(cuerpo)):
            if cuerpo[j] == "{":
                prof += 1
            elif cuerpo[j] == "}":
                prof -= 1
                if prof == 0:
                    yield i, cuerpo[i + 1:j]
                    break


def cuerpos_de_reto(cuerpo):
    """El enunciado de un E8 va en los hijos de `<Reto>`, no en una propiedad."""
    for m in re.finditer(r"<Reto\b", cuerpo):
        abre = cuerpo.find(">", m.end())
        fin = cuerpo.find("</Reto>", abre)
        if abre != -1 and fin != -1:
            yield abre, cuerpo[abre + 1:fin]


def pide_escribir_programa(texto, cuerpo, desplazamiento):
    """Ningún ejercicio pide escribir un programa desde cero.

    Está excluido por diseño de la taxonomía: aquí se lee, se traza, se
    diagnostica, se compara y se justifica; escribir desde cero es de los
    talleres evaluables.

    Se busca SOLO en enunciados —las propiedades y el cuerpo de `<Reto>`— y no
    en la prosa de la exposición. Ahí la frase es legítima («en el taller se le
    pedirá escribir un programa que…») y marcarla como falla haría que el
    verificador mintiera, que es peor que no comprobar.

    «¿Qué escribe el programa?» pregunta por la salida, no encarga nada, y
    hasta el 2026-11-02 la regla lo tomaba por un encargo: el capítulo 5 tuvo
    que redactar su pregunta de otro modo (H18). Ahora la deja pasar
    (`pregunta_por_la_salida`). Prueba negativa del 2026-11-02, en los dos
    sentidos:
      · pasan «¿Qué escribe el programa?», «¿Qué escribe el programa al
        terminar?», «Diga qué escribe la función con n = 0», «¿Qué cifra
        escribe el programa?», «¿Cuántas líneas escriben los programas?» y
        «Lo que escribe el programa no es la cuota»;
      · siguen fallando «Escriba un programa que calcule la cuota», «Escribe
        un programa que sume», «Escriba el programa que falta», «Lea el
        código y escriba una función que…», «Implemente un algoritmo que…»,
        «Diga qué hace y escriba un programa que…» y «¿Qué falta? Escriba el
        programa».
    Con la regla de antes, las seis primeras fallaban.
    """
    fallos = []
    trozos = [(p, v) for prop in PROPS_ENUNCIADO for p, v in valores_de(cuerpo, prop)]
    trozos += list(cuerpos_de_reto(cuerpo))
    for pos, valor in trozos:
        plano = re.sub(r"<[^>]*>", " ", valor)
        m = next((m for m in PIDE_PROGRAMA.finditer(plano)
                  if not pregunta_por_la_salida(plano, m)), None)
        if m:
            fallos.append(
                f"línea {linea_de(texto, desplazamiento + pos)}: «{m.group(0)}» pide "
                f"escribir código desde cero, y la taxonomía lo excluye")
    return fallos


def preguntas_imposibles(texto, cuerpo, desplazamiento):
    """Ninguna pregunta con varias respuestas correctas sin `multiple: true`.

    `Quiz` y `MCQ` deciden con esa bandera cómo se comporta la selección: sin
    ella, elegir una segunda opción **reemplaza** a la primera, mientras que la
    calificación sigue exigiendo el conjunto completo. Una pregunta con dos
    `correcta: true` y sin la bandera es, por tanto, **imposible de acertar**.

    No se ve en pantalla: la pregunta se pinta bien, se puede responder y el
    veredicto es «incorrecto» sin decir por qué. Se descubrió respondiendo el
    cuestionario del capítulo 2 con las diez respuestas buenas y obteniendo 9.

    La etiqueta «(selección múltiple)» la pinta el componente a partir de la
    bandera, así que escribirla a mano en el enunciado no arregla nada y además
    la duplica; eso se avisa aparte.

    Los comentarios `//` se retiran antes de mirar. No es un detalle: la primera
    versión de esta regla no encontraba nada porque el comentario que explica la
    bandera la escribe, y bastaba con eso para que la regla se diera por
    satisfecha. Lo descubrió su propia prueba negativa, que es exactamente para
    lo que sirve.

    Desde la auditoría del capítulo 4 mira los ítems por su lista `opciones` y
    no por la palabra `pregunta:`. Antes solo veía los objetos de `Quiz`, que la
    escriben con dos puntos; un `<MCQ>` o un `<Comparador>` sueltos la escriben
    como prop JSX, `pregunta=`, y quedaban fuera. Se comprobó quitándole la
    bandera a un `<MCQ>` de dos respuestas correctas: la regla daba verde a un
    ejercicio imposible de acertar. Y la bandera se acepta en sus dos formas,
    `multiple: true` y `multiple={{true}}`, según dónde viva la pregunta.
    """
    fallos = []
    limpio = _sin_comentarios(cuerpo)
    items = items_de_opciones(limpio)
    for k, (ini, fin, opciones) in enumerate(items):
        correctas = sum(1 for _t, ok in opciones if ok)
        if correctas <= 1:
            continue
        # La bandera va cerca, pero a un lado distinto según la forma: en el
        # objeto de `Quiz` va DESPUÉS de la lista y en un componente suelto
        # ANTES, como prop JSX. Se mira todo lo que hay entre el ítem anterior
        # y el siguiente: es exacto y no se cuela en el vecino.
        desde = items[k - 1][1] if k else 0
        hasta = items[k + 1][0] if k + 1 < len(items) else len(limpio)
        if re.search(r"\bmultiple\s*(?::\s*true|=\s*\{\s*true\s*\})", limpio[desde:hasta]):
            continue
        fallos.append(
            f"línea {linea_de(texto, desplazamiento + ini)}: la pregunta tiene "
            f"{correctas} opciones correctas y no declara `multiple: true` ni "
            f"`multiple={{true}}`, así que es imposible de acertar")
    return fallos


def etiqueta_multiple_a_mano(texto, cuerpo, desplazamiento):
    """La etiqueta «(selección múltiple)» la pone el componente, no el autor."""
    avisos = []
    for m in re.finditer(r"pregunta:\s*['\"][^'\"]*\(selecci[óo]n m[úu]ltiple\)", cuerpo):
        avisos.append(
            f"línea {linea_de(texto, desplazamiento + m.start())}: «(selección "
            f"múltiple)» escrito en el enunciado; el componente ya la pinta a "
            f"partir de `multiple: true` y aquí saldría dos veces")
    return avisos


def clave_siempre_en_el_mismo_sitio(texto, cuerpo, desplazamiento):
    """Ninguna tanda de preguntas pone la respuesta correcta siempre en la misma letra.

    Un cuestionario cuyas diez claves son la «a» se responde entero sin leer una
    sola pregunta, y califica 10 sobre 10. El defecto no se ve al escribirlo
    —cada pregunta se redacta por separado, y lo natural es poner primero la
    respuesta buena y después inventar los distractores— ni al responderlo, si
    se responde de verdad; solo se ve contando.

    Apareció al escribir el cuestionario del capítulo 3: sus diez claves habían
    quedado en la «a». Al medir los otros dos capítulos resultó que no era un
    descuido de ese día sino el patrón de todo el material.

    La regla mira cada bloque `<Quiz>` por separado, porque es la tanda que el
    estudiante responde de una sentada. Exige al menos cuatro preguntas: por
    debajo de eso, que coincidan puede ser casualidad. De cada pregunta toma la
    posición de la PRIMERA opción correcta —basta para el patrón, y así una
    pregunta de selección múltiple no queda fuera de la cuenta—.

    No hizo falta fabricarle una prueba negativa: los capítulos 1 y 2 la traían
    puesta, y la regla los señaló en cuanto se ejecutó —doce claves en la «a»
    repartidas en dos `Quiz`, y nueve de diez en la «b»—. Fueron ellos, además,
    los que afinaron el umbral: con la primera versión, que exigía unanimidad, el
    capítulo 2 pasaba en verde.
    """
    fallos = []
    letras = "abcdefgh"
    sin_comentarios = re.sub(r"//[^\n]*", lambda c: " " * len(c.group(0)), cuerpo)
    for q in re.finditer(r"<Quiz\b", sin_comentarios):
        # La tanda llega hasta el cierre del componente. Se corta en el `<Quiz`
        # siguiente si lo hubiera, que es más barato que equilibrar llaves.
        sig = sin_comentarios.find("<Quiz", q.end())
        tanda = sin_comentarios[q.start():sig if sig != -1 else len(sin_comentarios)]
        posiciones = []
        for m in re.finditer(r"\bpregunta:\s*", tanda):
            fin = tanda.find("justificacion:", m.end())
            trozo = tanda[m.end():fin if fin != -1 else len(tanda)]
            opciones = [o.start() for o in re.finditer(r"\{\s*texto:", trozo)]
            if not opciones:
                continue
            for i, ini in enumerate(opciones):
                hasta = opciones[i + 1] if i + 1 < len(opciones) else len(trozo)
                if re.search(r"correcta:\s*true", trozo[ini:hasta]):
                    posiciones.append(i)
                    break
        n = len(posiciones)
        if n < 4:
            continue
        sitio = max(set(posiciones), key=posiciones.count)
        repiten = posiciones.count(sitio)
        # Todas iguales desde cuatro preguntas; o todas menos una desde seis. La
        # segunda mitad de la regla existe porque el capítulo 2 tenía nueve de
        # diez claves en la «b» y la primera versión, que exigía unanimidad, lo
        # dejaba pasar: la décima pregunta es de selección múltiple y su primera
        # correcta cae en otro sitio. Nueve de diez no es casualidad.
        if repiten == n or (n >= 6 and n - repiten <= 1):
            cuantas = "todas" if repiten == n else f"{repiten} de {n}"
            fallos.append(
                f"línea {linea_de(texto, desplazamiento + q.start())}: en este "
                f"`Quiz` de {n} preguntas, {cuantas} tienen la respuesta correcta "
                f"en la misma posición (la «{letras[sitio]}»), así que se acierta "
                f"sin leerlas")
    return fallos


# --------------------------------------------------- 13 · plantilla al día
# La comprobación 1 mira capítulo contra `lp-base.html`, y esa cadena tiene un
# eslabón antes: `lp-base.html` contra sus fuentes. Si alguien edita
# `lp-core-extra.jsx` y no ensambla, los tres capítulos coinciden con una
# plantilla vieja y las doce comprobaciones dan verde mientras el material
# corre la librería anterior. Pasó al escribir el `Trazador`: el capítulo se
# abrió en blanco con un error de React que no dice qué componente lo produjo.
#
# De paso cubre la trampa 1 del procedimiento —`ensamblar.py` lee el `head` del
# capítulo 1, así que ese archivo es fuente y destino a la vez—: tocarlo también
# deja la plantilla desactualizada, y hasta ahora eso no lo detectaba nada.
def plantilla_desactualizada():
    esperado = ensamblar.construir()
    real = BASE.read_text(encoding="utf-8")
    if esperado == real:
        return None
    a, b = esperado.splitlines(), real.splitlines()
    for i, (x, y) in enumerate(zip(a, b)):
        if x != y:
            return (f"lp-base.html no coincide con sus fuentes (primera diferencia en la "
                    f"línea {i + 1})\n        ejecute: python3 _plantilla/ensamblar.py")
    return (f"lp-base.html no coincide con sus fuentes ({len(real)} líneas en disco, "
            f"{len(esperado)} al ensamblar)\n        ejecute: python3 _plantilla/ensamblar.py")


# ------------------------------------------------------------ 20 · head al día
# Las reglas 1 y 13 cubren LP-CORE y la plantilla, pero no el `head` de los
# capítulos: `ensamblar.py` lo lee del 1 y `migrar.py` estampa solo LP-CORE y el
# `App`, así que un cambio en el CSS o en las librerías del `head` llega a los
# demás capítulos solo si alguien lo copia a mano. Se vio el 2026-10-21 al
# cambiar la transición de `.lp-card`: el capítulo 3 con el `head` anterior
# pasaba las diecinueve reglas en verde.
def head_comun(texto):
    """El `head` —hasta `<script type="text/babel">`— sin título ni descripción.

    Se vacían el texto del `<title>` y el `content` de la descripción, que son lo
    único propio de cada capítulo; la descripción se localiza por la etiqueta,
    como en `ensamblar.py`. Vaciar no quita líneas, así que los números de línea
    siguen siendo los del archivo. None si no está el ancla.
    """
    fin = texto.find(ensamblar.ANCLA_FIN_HEAD)
    if fin == -1:
        return None
    head = texto[:fin + len(ensamblar.ANCLA_FIN_HEAD)]
    head = re.sub(r"<title>[^<]*</title>", "<title></title>", head, count=1)
    return re.sub(r'(<meta name="description"[^>]*?content=")[^"]*"', r'\1"', head, count=1)


def head_desactualizado(texto):
    fuente = ensamblar.FUENTE.read_text(encoding="utf-8")
    referencia = head_comun(fuente)
    if referencia is None:
        return f"no se encontró «{ensamblar.ANCLA_FIN_HEAD}» en {ensamblar.FUENTE.name}"
    propio = head_comun(texto)
    if propio is None:
        return f"no se encontró «{ensamblar.ANCLA_FIN_HEAD}»: no se pudo comparar el head"
    if propio == referencia:
        return None
    # Se compara la versión vaciada y se muestran las líneas tal como están en
    # cada archivo: la vaciada enseñaría un `<title></title>` que nadie escribió.
    mostrar = lambda lineas, i: lineas[i].strip()[:100] if i < len(lineas) else "(nada)"
    pares = zip_longest(propio.splitlines(), referencia.splitlines())
    for i, (x, y) in enumerate(pares):
        if x != y:
            return (f"el head difiere del de {ensamblar.FUENTE.name} en la línea {i + 1}\n"
                    f"        aquí:   {mostrar(texto.splitlines(), i)}\n"
                    f"        cap. 1: {mostrar(fuente.splitlines(), i)}\n"
                    f"        el head es común: se cambia en el 1, fuente de ensamblar.py, "
                    f"y se copia a los demás")
    return None


def _sin_comentarios(cuerpo):
    """Los comentarios `//` sustituidos por espacios de la misma longitud.

    No se borran: así las posiciones no se mueven y el número de línea que se
    informa sigue siendo el del archivo. Y se retiran antes de mirar porque el
    comentario que explica la bandera `multiple` la escribe literalmente, y con
    eso la regla 12 se daba por satisfecha. Lo cazó su propia prueba negativa.
    """
    return re.sub(r"//[^\n]*", lambda c: " " * len(c.group(0)), cuerpo)


def _cuestionario_final(limpio):
    """Dónde empieza y dónde acaba el cuestionario final: (inicio, fin), o None.

    Es el ÚLTIMO `<Quiz>` del capítulo, no el primero. Las reglas 18 y 19 lo
    buscaban con `find`, que da igual mientras haya uno solo; pero el capítulo
    1 tiene además un minicuestionario en cada una de sus tres primeras
    secciones, y ahí las dos miraban el de la sección 1. La 19 contaba como
    del cuestionario final las preguntas de los cuatro, y al declararlas en el
    final avisaba que «unas sí y otras no»; la 18 comparaba el final solo
    contra lo anterior a la sección 1 y tomaba por preguntas del cuestionario
    los ejercicios de las secciones 2 a 4.
    """
    q = limpio.rfind("<Quiz")
    if q == -1:
        return None
    cierre = re.search(r"\]\}\s*/>", limpio[q:])
    return q, (q + cierre.end() if cierre else len(limpio))


def items_de_opciones(cuerpo):
    """Cada lista `opciones` del capítulo, en orden de aparición.

    Las hay de dos formas y hasta la auditoría del capítulo 4 solo se miraba
    una: `opciones: [...]` dentro de un objeto de `Quiz`, y `opciones={[...]}`
    como prop de un `<MCQ>` o un `<Comparador>` sueltos. La regla 12 buscaba
    `pregunta:` con dos puntos, así que los sueltos —que son la mayoría de los
    ejercicios— quedaban fuera de su radar. Se comprobó: un `<MCQ>` con dos
    respuestas correctas y sin bandera pasaba en verde.

    Devuelve (inicio, fin, [(texto, es_correcta), ...]) por ítem.
    """
    items = []
    for m in re.finditer(r"opciones\s*(?:=\{|:)\s*\[", cuerpo):
        ini = cuerpo.rindex("[", m.start(), m.end())
        prof, i = 0, ini
        while i < len(cuerpo):
            if cuerpo[i] == "[":
                prof += 1
            elif cuerpo[i] == "]":
                prof -= 1
                if prof == 0:
                    break
            i += 1
        bloque, opciones, prof2, desde = cuerpo[ini:i + 1], [], 0, None
        for j, ch in enumerate(bloque):
            if ch == "{":
                if prof2 == 0:
                    desde = j
                prof2 += 1
            elif ch == "}":
                prof2 -= 1
                if prof2 == 0 and desde is not None:
                    trozo = bloque[desde:j + 1]
                    t = re.search(r"texto:\s*'(.*?)'(?=\s*,\s*correcta)", trozo, re.S)
                    opciones.append((t.group(1) if t else "",
                                     bool(re.search(r"correcta:\s*true", trozo))))
                    desde = None
        if opciones:
            items.append((ini, i + 1, opciones))
    return items


# Las dos preguntas de opción múltiple de un `DetectaError`, con su clave: el
# Paso 2 (el tipo de error) y el Paso 3 (la consecuencia).
PREGUNTAS_DE_DETECTAERROR = (("tipos", "tipoCorrecto"), ("consecuencias", "consecuenciaCorrecta"))


def items_de_detectaerror(limpio):
    """Los pasos 2 y 3 de cada `DetectaError`, como ítems de opción múltiple.

    No se escriben con `opciones` —son cadenas sueltas y la clave va aparte,
    como índice—, así que `items_de_opciones` no los ve. Hasta el 2026-10-27
    la regla 16 los leía con su propia expresión y la 17 no los miraba: tres
    E3 publicados delataban el tipo correcto por el tamaño y pasaban en verde.

    Devuelve (inicio, [(texto, es_clave), ...]) por pregunta. Solo cuenta un
    arreglo escrito en el propio ejercicio; si la clave no señala ninguna
    opción, ninguna sale como clave (de eso avisa la regla 24).
    """
    items = []
    for ini, bloque in bloques_con_posicion(limpio, "DetectaError"):
        for prop, prop_clave in PREGUNTAS_DE_DETECTAERROR:
            m = re.search(r"\b" + prop + r"\s*=\s*\{\s*\[", bloque)
            if not m:
                continue
            textos = re.findall(r"'((?:[^'\\]|\\.)*)'", valor_de_prop(bloque, prop), re.S)
            clave = (valor_de_prop(bloque, prop_clave) or "").strip()
            k = int(clave) if clave.isdigit() else None
            items.append((ini + m.start(), [(texto, n == k) for n, texto in enumerate(textos)]))
    return items


def claves_del_capitulo(cuerpo):
    """Posición de la clave en TODOS los ítems, en orden de lectura.

    Incluye los pasos 2 y 3 de los `DetectaError` —el tipo y la consecuencia—,
    que también son preguntas de opción múltiple aunque no se escriban con
    `opciones`.
    """
    limpio = _sin_comentarios(cuerpo)
    claves = []
    items = [(ini, opciones) for ini, _fin, opciones in items_de_opciones(limpio)]
    for ini, opciones in items + items_de_detectaerror(limpio):
        primera = next((k for k, (_t, ok) in enumerate(opciones) if ok), None)
        if primera is not None:
            claves.append((ini, primera, len(opciones)))
    claves.sort()
    return claves


def clave_previsible_en_el_capitulo(texto, cuerpo, desplazamiento):
    """La clave no se concentra en una letra ni encadena rachas largas.

    La regla 14 mira cada `<Quiz>` por separado, que es la tanda que el
    estudiante responde de una sentada, y exige casi unanimidad. Esta mira el
    capítulo ENTERO —los MCQ de sección, los comparadores y los tipos de los
    `DetectaError`, que son la mayoría de los ítems y que aquella no ve— y se
    conforma con mucho menos.

    Hizo falta porque el capítulo 4 llegó a la auditoría con **14 de 17 claves
    en la «b»**, cinco de ellas seguidas, y la regla 14 lo dejaba pasar: su
    `<Quiz>` tenía 8 de 10, y «todas menos una» son 9. Marcando siempre la «b»
    se sacaba 8 sobre 10 y el componente felicitaba por el dominio del tema.

    Umbrales medidos contra los cuatro capítulos ya escritos, que reparten como
    mucho un 38 % en una posición y no encadenan más de dos seguidas.
    """
    letras = "abcdefgh"
    claves = claves_del_capitulo(cuerpo)
    if len(claves) < 8:
        return []
    fallos = []
    posiciones = [p for _i, p, _n in claves]
    sitio = max(set(posiciones), key=posiciones.count)
    repiten = posiciones.count(sitio)
    if repiten * 2 > len(posiciones):
        fallos.append(
            f"{repiten} de las {len(posiciones)} claves del capítulo están en la "
            f"misma posición (la «{letras[sitio]}»): se acierta la mayoría sin leer")
    racha = inicio = 1
    for k in range(1, len(posiciones)):
        if posiciones[k] == posiciones[k - 1]:
            racha += 1
            if racha >= 4:
                fallos.append(
                    f"línea {linea_de(texto, desplazamiento + claves[k][0])}: "
                    f"{racha} ejercicios seguidos con la clave en la «{letras[posiciones[k]]}»")
                break
        else:
            racha = 1
    return fallos


# Dos varas para la misma sospecha. La primera caza el caso extremo; la
# segunda, el corriente, que es el que más abunda. Ver `clave_mas_larga`.
FACTOR_SOBRE_MAYOR = 1.8
FACTOR_SOBRE_MEDIA = 1.5

# En un ítem con opciones cortas la proporción sola no basta: `'10'` es el
# doble que `'7'` y nadie lo ve. Ahí se exige además que la clave le saque al
# distractor más largo este margen, en caracteres.
OPCION_CORTA = 20
MARGEN_EN_CORTAS = 8


def clave_mas_larga(texto, cuerpo, desplazamiento):
    """La respuesta correcta no se delata por ser mucho más larga que el resto.

    Es el sesgo clásico, y nace del oficio: se redacta primero la buena —con
    sus matices, sus «pero» y sus «de modo que»— y después se inventan tres
    frases cortas. Quien no sabe el tema marca la larga y acierta.

    Se mide con DOS varas, porque una sola dejaba pasar demasiado. La primera
    compara contra el distractor más largo y solo salta si la clave casi lo
    dobla: es el caso extremo. La segunda compara contra la MEDIA de los
    distractores y exige además que la clave sea la más larga de todas; es la
    que ve el caso corriente —84 caracteres contra 68, 54 y 46— que la primera
    ni roza, porque 84 no llega a 1,8 × 68.

    La segunda vara se añadió el 2026-09-28, auditando las preguntas del
    capítulo 4: dos ítems se delataban por tamaño y el verificador los daba por
    buenos. Al encenderla aparecieron 17 en los cuatro capítulos, la mayoría en
    el 2 y el 3, que nunca se habían revisado con este criterio.

    Cuando alguna opción es corta —menos de 20 caracteres: cifras, «RAM»,
    «False»— las dos varas no bastan, porque ahí la proporción no dice nada:
    `'10'` es el doble que `'7'`. Se exige además que la clave le saque al
    distractor más largo al menos 8 caracteres, que es lo que la hace visible.
    Hasta el 2026-09-28 esos ítems no se medían, y el capítulo 1 tenía ocho
    claves que se delataban así, casi todas con su cuenta al lado:
    `'21 (16 + 4 + 1 = 21)'` contra `'17'` y `'10101'`. El margen sale de lo
    medido: el caso real más ajustado le sacaba 9 (`'255 (2⁸ - 1).'` contra
    `'1024'`), y las listas de cifras se diferencian en 1 a 4.

    Desde el 2026-10-27 mira también los `tipos` y las `consecuencias` de los
    `DetectaError`, que antes no veía: dos E3 del capítulo 1 y uno del 3 se
    delataban así.
    """
    avisos = []
    limpio = _sin_comentarios(cuerpo)
    items = [(ini, opciones) for ini, _fin, opciones in items_de_opciones(limpio)]
    for ini, opciones in items + items_de_detectaerror(limpio):
        largos = [len(t) for t, _ok in opciones]
        correctas = [k for k, (_t, ok) in enumerate(opciones) if ok]
        if len(correctas) != 1 or len(opciones) < 3:
            continue
        c = largos[correctas[0]]
        otros = [l for k, l in enumerate(largos) if k != correctas[0]]
        media = sum(otros) / len(otros)
        if min(largos) < OPCION_CORTA and c - max(otros) < MARGEN_EN_CORTAS:
            continue
        if c >= FACTOR_SOBRE_MAYOR * max(otros):
            motivo = f"mide {c} caracteres y el distractor más largo {max(otros)}"
        elif c == max(largos) and c >= FACTOR_SOBRE_MEDIA * media:
            motivo = (f"mide {c} caracteres, es la más larga de las {len(opciones)} "
                      f"y los distractores promedian {media:.0f}")
        else:
            continue
        avisos.append(
            f"línea {linea_de(texto, desplazamiento + ini)}: la opción correcta "
            f"{motivo}; se acierta por el tamaño")
    return avisos


# Los operadores se convierten en palabras ANTES de barrer la puntuación. Si
# no, `re.sub` los borra y `score < 680` y `score <= 680` quedan idénticos:
# justo la distinción de frontera que este capítulo enseña. El orden importa,
# los de dos signos van primero.
OPERADORES = ((">=", " ge "), ("<=", " le "), ("<>", " ne "), ("!=", " ne "),
              ("==", " eq "), (">", " gt "), ("<", " lt "))

# Palabras sin carga. `y`, `o`, `no` y `si` NO están: en este material son
# operadores lógicos, y borrarlos haría iguales una conjunción y una disyunción.
PALABRAS_VACIAS = {
    "a", "al", "ante", "con", "como", "cual", "cuando", "de", "del", "desde",
    "e", "el", "ella", "ellas", "ellos", "en", "entre", "es", "esa", "ese",
    "eso", "esta", "este", "esto", "ha", "hay", "la", "las", "le", "les", "lo",
    "los", "mas", "me", "mi", "muy", "para", "pero", "por", "porque", "que",
    "se", "sea", "ser", "son", "su", "sus", "tan", "te", "un", "una", "uno",
    "unos", "unas", "ya",
}


def _normaliza(t):
    t = t.lower().replace("á", "a").replace("é", "e").replace("í", "i")
    t = t.replace("ó", "o").replace("ú", "u").replace("ñ", "n")
    for signo, palabra in OPERADORES:
        t = t.replace(signo, palabra)
    return re.sub(r"[^a-z0-9]+", " ", t).strip()


def _copia_literal(a, b):
    """Una dice lo mismo que la otra palabra por palabra, o la contiene.

    La inclusión es la que faltaba: la opción `score < 680 O endeudamiento >= 40`
    del cuestionario era la del ejercicio de la sección 1 sin el `rechazado <- `
    de delante, y la comparación de cadenas enteras no la veía.
    """
    na, nb = _normaliza(a), _normaliza(b)
    if na == nb:
        return True
    corta, larga = (na, nb) if len(na) <= len(nb) else (nb, na)
    return len(corta) >= 20 and corta in larga


def _parafrasea(a, b):
    """Dicen lo mismo con otras palabras: comparten la mitad de las que pesan."""
    ca = {p for p in _normaliza(a).split() if p not in PALABRAS_VACIAS}
    cb = {p for p in _normaliza(b).split() if p not in PALABRAS_VACIAS}
    if len(ca) < 3 or len(cb) < 3:
        return False
    return len(ca & cb) / len(ca | cb) >= 0.5


def opcion_repetida(texto, cuerpo, desplazamiento):
    """El cuestionario final no vuelve a plantear un ejercicio ya respondido.

    Un cuestionario integrador que repite lo que el estudiante acaba de hacer
    mide memoria de la respuesta, no transferencia. Se comprueba de dos formas,
    y las dos nacieron del mismo capítulo:

    1. COPIA de una opción. La primera versión comparaba las cadenas enteras y
       la venció un prefijo: la opción `score < 680 O endeudamiento >= 40` del
       cuestionario era la del ejercicio de la sección 1 sin el `rechazado <- `
       de delante. Ahora también mira si una contiene a la otra.

    2. PARÁFRASIS del ítem entero. Es la que faltaba, y la descubrió el propio
       arreglo anterior: una pregunta repetía las cuatro categorías de defecto
       del `DetectaError` de la sección 4, se «arregló» reescribiendo la clave
       —con lo que pasó la comprobación 1— y las otras tres siguieron siendo
       las mismas. Así que no basta con vigilar opción por opción: si DOS o más
       opciones de una pregunta dicen lo que decía un ejercicio anterior, lo
       repetido es la pregunta, por mucho que ninguna coincida al pie de la
       letra. Con una sola no se avisa: dos preguntas distintas sobre el mismo
       concepto comparten vocabulario sin ser la misma, y avisar ahí sería
       ruido.

    Se comparan las opciones del cuestionario contra las de todo lo anterior,
    incluidos los `tipos` y las `consecuencias` de los `DetectaError`, que
    también son opciones.
    """
    avisos = []
    limpio = _sin_comentarios(cuerpo)
    final = _cuestionario_final(limpio)
    if final is None:
        return []
    q, fin_q = final
    antes, despues = [], []
    for ini, _fin, opciones in items_de_opciones(limpio):
        if ini >= fin_q:
            continue
        destino = despues if ini > q else antes
        destino.append((ini, [t for t, _ok in opciones if len(t) >= 25]))
    for ini, opciones in items_de_detectaerror(limpio):
        largas = [t for t, _ok in opciones if len(t) >= 25]
        if largas:
            antes.append((ini, largas))

    for ini, opciones in despues:
        linea_q = linea_de(texto, desplazamiento + ini)
        for ini_a, previas in antes:
            linea_a = linea_de(texto, desplazamiento + ini_a)
            for t in opciones:
                if any(_copia_literal(t, p) for p in previas):
                    avisos.append(
                        f"línea {linea_q}: esta opción del cuestionario repite "
                        f"una de la línea {linea_a}: «{t[:55]}…»")
            calcadas = [t for t in opciones
                        if any(_parafrasea(t, p) for p in previas)]
            if len(calcadas) >= 2:
                avisos.append(
                    f"línea {linea_q}: {len(calcadas)} de las {len(opciones)} "
                    f"opciones dicen lo mismo que las de la línea {linea_a}; "
                    f"la pregunta repite un ejercicio ya respondido, aunque "
                    f"esté reescrita")
    return avisos

def cobertura_del_cuestionario(texto, cuerpo, desplazamiento):
    """El cuestionario final toca todas las secciones del `curriculum`.

    Se comprueba solo si las preguntas lo declaran con `seccion: 'capN'`. No se
    puede adivinar a qué sección pertenece una pregunta leyéndola, y adivinarlo
    mal sería peor que no comprobarlo; declararlo cuesta una línea por pregunta
    y deja escrita la intención.

    Hizo falta porque el cuestionario del capítulo 4 no tenía **ni una** pregunta
    de su sección 6 —la de los casos financieros, donde vive el resultado de
    aprendizaje del syllabus— mientras la 5 se llevaba tres.

    Las secciones se leen del arreglo `curriculum`, no de cualquier `id:` del
    capítulo: la primera versión los recogía todos y en el capítulo 2 exigía
    preguntas de «terminal», «entrada» o «decision», que son los símbolos del
    diagrama de flujo. En los capítulos 3 y 4 no había otro `id:` y funcionaba
    por casualidad.

    Devuelve (problemas, avisos), como `jsx_compila`. Un cuestionario sin
    ninguna etiqueta es un aviso y no un fallo: no es que esté mal, es que no
    se pudo comprobar. Antes callaba, y así estuvieron los capítulos 1, 2 y 3
    hasta el 2026-09-28 sin que nada lo dijera; al declararlo, el 1 resultó no
    tener ninguna pregunta de su sección 4.
    """
    limpio = _sin_comentarios(cuerpo)
    final = _cuestionario_final(limpio)
    if final is None:
        return [], []
    q, fin_q = final
    linea = linea_de(texto, desplazamiento + q)
    zona = limpio[q:fin_q]
    declaradas = set(re.findall(r"seccion:\s*'([^']+)'", zona))
    if not declaradas:
        return [], [f"línea {linea}: ninguna pregunta del cuestionario final "
                    f"declara `seccion`, así que no se comprobó que cubra todas "
                    f"las secciones"]
    n_preguntas = len(re.findall(r"\bpregunta:\s*", zona))
    if len(re.findall(r"seccion:\s*'", zona)) != n_preguntas:
        return [f"línea {linea}: unas preguntas del `Quiz` declaran `seccion` y "
                f"otras no; o todas o ninguna"], []
    cur = re.search(r"const\s+curriculum\s*=\s*\[(.*?)\n\s*\];", limpio, re.S)
    if not cur:
        return [f"línea {linea}: no se encontró el arreglo `curriculum`, no se "
                f"puede comprobar la cobertura"], []
    secciones = [m for m in re.findall(r"\bid:\s*'([^']+)'", cur.group(1))
                 if m not in ("portada", "eval")]
    ajenas = sorted(declaradas - set(secciones))
    if ajenas:
        return [f"línea {linea}: el cuestionario declara secciones que no están "
                f"en el `curriculum`: {', '.join(ajenas)}"], []
    faltan = [x for x in secciones if x not in declaradas]
    if faltan:
        return [f"línea {linea}: el cuestionario no tiene ninguna pregunta de "
                f"{', '.join(faltan)}"], []
    return [], []


# ---------------------------------------------- 22 · almacenamiento protegido
# H16 del capítulo 5: sin almacenamiento, `localStorage.getItem` lanza un
# `SecurityError`, y dentro del inicializador de un `useState` eso desmonta el
# árbol entero. LP-CORE lo envuelve en `leerGuardado` y `guardar`; LP-CORE lo
# cubre la regla 1, y esta mira lo que no: el contenido y el `App` del capítulo.
def almacenamiento_directo(texto, cuerpo, desplazamiento):
    sin_bloques = re.sub(r"/\*[\s\S]*?\*/", lambda c: re.sub(r"[^\n]", " ", c.group(0)), cuerpo)
    limpio = _sin_comentarios(sin_bloques)
    return [f"línea {linea_de(texto, desplazamiento + m.start())}: `{m.group(0)}` directo; "
            f"use leerGuardado(clave) y guardar(clave, valor), que no lanzan sin almacenamiento"
            for m in re.finditer(r"\b(?:localStorage|sessionStorage)\b", limpio)]


# ---------------------------------------------------------------- 23 · App al día
# `migrar.py` estampa dos regiones, LP-CORE y el `App`, y la regla 1 vigilaba
# solo la primera. El 2026-10-20, `comprobar_cifras.js --corregir` puso el
# espacio duro de «{progreso} %» en el `App` de los cinco capítulos y no en
# `lp-demo.jsx`, que es su fuente; las veintiuna reglas siguieron en verde, y el
# 2026-10-27 una reestampada se lo quitó. La regla 21 lo señala entonces como
# una cifra del capítulo, y su `--corregir` lo devuelve al capítulo y no a la
# fuente: el mismo ciclo otra vez. Las anclas son las de `migrar.py`: se compara
# exactamente lo que él sobrescribe.
def app_desactualizado(texto):
    lineas = texto.splitlines()
    base = BASE.read_text(encoding="utf-8").splitlines()
    try:
        bi, bj = migrar.tramo_app(base)
    except migrar.Fallo as e:
        return f"en lp-base.html, {e}: no se pudo comparar el App"
    try:
        i, j = migrar.tramo_app(lineas)
    except migrar.Fallo as e:
        return f"{e}: no se pudo comparar el App"
    propio, referencia = lineas[i:j + 1], base[bi:bj + 1]
    if propio == referencia:
        return None
    # La columna y el carácter, porque la diferencia que dio origen a la regla es
    # un espacio duro contra uno normal: las dos líneas se ven idénticas.
    caracter = lambda c: f"«{c}» (U+{ord(c):04X})" if c.isprintable() and not c.isspace() else f"U+{ord(c):04X}"
    for k, (x, y) in enumerate(zip_longest(propio, referencia)):
        if x != y:
            donde = ""
            if x is not None and y is not None:
                c = next((n for n, (a, b) in enumerate(zip(x, y)) if a != b), min(len(x), len(y)))
                donde = (f"        columna {c + 1}: "
                         f"{caracter(x[c]) if c < len(x) else 'fin de línea'} aquí, "
                         f"{caracter(y[c]) if c < len(y) else 'fin de línea'} en la base\n")
            return (f"el App difiere del de lp-base.html en la línea {i + k + 1}\n"
                    f"        aquí:  {(x if x is not None else '(nada)').strip()[:100]}\n"
                    f"        base:  {(y if y is not None else '(nada)').strip()[:100]}\n"
                    f"{donde}"
                    f"        el App es plantilla: se cambia en lp-demo.jsx, se ensambla y se "
                    f"reestampa con migrar.py; editado aquí, la próxima reestampada lo deshace")
    return None


# ------------------------------------------------------------ 24 · E3 completo
# La taxonomía pide al E3 nombrar el error y ANTICIPAR su consecuencia. Hasta el
# 2026-10-27 `DetectaError` pedía la línea y el tipo y luego mostraba el
# `impacto`, sin preguntarlo. Ahora tiene un Paso 3; sin `consecuencias` se
# queda en dos pasos en vez de dejar el capítulo en blanco, y por eso hace
# falta la regla: olvidarlas daba un ejercicio a medias en verde.
def e3_sin_consecuencia(texto, cuerpo, desplazamiento):
    fallos = []
    for ini, bloque in bloques_con_posicion(_sin_comentarios(cuerpo), "DetectaError"):
        donde = f"línea {linea_de(texto, desplazamiento + ini)}"
        valor = valor_de_prop(bloque, "consecuencias")
        clave = (valor_de_prop(bloque, "consecuenciaCorrecta") or "").strip()
        if valor is None:
            fallos.append(f"{donde}: sin `consecuencias`; el E3 pide anticipar la "
                          f"consecuencia, no solo mostrarla en el `impacto`")
            continue
        if not re.match(r"\s*\[", valor):
            fallos.append(f"{donde}: `consecuencias` no es un arreglo escrito en el "
                          f"ejercicio; la regla no puede contar sus opciones")
            continue
        n = len(re.findall(r"'((?:[^'\\]|\\.)*)'", valor, re.S))
        if n < 3:
            fallos.append(f"{donde}: `consecuencias` trae {n} opciones; hacen falta al menos 3")
        elif not clave.isdigit() or int(clave) >= n:
            fallos.append(f"{donde}: `consecuenciaCorrecta` falta o no señala ninguna "
                          f"de las {n} consecuencias")
    return fallos


# ------------------------------- 33 · trazas y comparadores con su salida
# El código de una traza o de un comparador es material del ejercicio, no un
# bloque de demostración: si trae `#> 760250`, trae la respuesta. Se resuelve
# el valor de la propiedad hasta el texto: un literal en el sitio, una
# constante, `CONSTANTE.vba`, o una constante definida a partir de otra. Lo
# que pase por `sinSalida(...)` se da por limpio, que es lo que hace esa
# función. Prueba negativa del 2026-12-03, sobre copias del capítulo 7: quitar
# `sinSalida` de una traza avisa en los cuatro lenguajes; quitarlo de la
# constante `CMP_CELDA_TEXTO` avisa por las dos versiones del comparador; un
# `'>` dentro de un literal en el sitio avisa; con `salida-ok` en la línea del
# componente o en la anterior, calla, y dos líneas antes no; una traza con
# salida escrita dentro de un comentario no avisa; y un `//>` en un literal en
# el sitio sí (con `_sin_comentarios` no avisaba: borra desde `//`).
LINEA_DE_SALIDA = re.compile(r"^[ \t]*(//>|#>|'>)", re.M)


def _definicion_de(texto, nombre):
    """Texto con que se define `const nombre = …`, o None."""
    m = re.search(r"\bconst\s+" + re.escape(nombre) + r"\s*=\s*", texto)
    if not m:
        return None
    resto = texto[m.end():]
    if resto.startswith("{"):
        cierre = re.search(r"\n\s{0,12}\};", resto)
        return resto[:cierre.start()] if cierre else resto[:8000]
    if resto.startswith("`"):
        cierre = re.search(r"(?<!\\)`", resto[1:])
        return resto[:cierre.end() + 1] if cierre else resto[:8000]
    return resto[:resto.find(";")] if ";" in resto else resto[:400]


def _salidas_en(texto, expresion, visto=()):
    """Prefijos de salida que trae el código al que apunta `expresion`."""
    e = expresion.strip()
    if "sinSalida(" in e:
        return set()
    if e.startswith("`") or e.startswith("{"):
        return set(LINEA_DE_SALIDA.findall(e))
    m = re.match(r"([A-Za-z_][A-Za-z0-9_]*)(?:\.(\w+))?", e)
    if not m or m.group(1) in visto:
        return set()
    definicion = _definicion_de(texto, m.group(1))
    if definicion is None:
        return set()
    if m.group(2) and definicion.startswith("{"):
        campo = re.search(r"\b" + m.group(2) + r"\s*:\s*`((?:[^`\\]|\\.)*)`", definicion, re.S)
        definicion = "`" + campo.group(1) + "`" if campo else ""
    return _salidas_en(texto, definicion, visto + (m.group(1),))


def ejercicio_con_su_salida(texto, cuerpo, desplazamiento):
    avisos = []
    # Solo los comentarios de bloque: `_sin_comentarios` borraría también las
    # líneas `//>` del pseudocódigo, que son justo lo que se busca.
    limpio = re.sub(r"/\*.*?\*/", lambda c: re.sub(r"[^\n]", " ", c.group(0)), cuerpo, flags=re.S)
    for componente in ("TablaTraza", "Comparador"):
        for ini, bloque in bloques_con_posicion(limpio, componente):
            n = linea_de(texto, desplazamiento + ini)
            if "salida-ok" in "\n".join(texto.splitlines()[max(n - 2, 0):n]):
                continue
            if componente == "TablaTraza":
                expresiones = [valor_de_prop(bloque, "codigo")]
            else:
                expresiones = []
                for lado in ("a", "b"):
                    v = valor_de_prop(bloque, lado) or ""
                    c = re.search(r"\bcodigo\s*:\s*", v)
                    expresiones.append(v[c.end():] if c else None)
            prefijos = set()
            for e in expresiones:
                if e:
                    prefijos |= _salidas_en(texto, e)
            if prefijos:
                avisos.append(
                    f"línea {n}: el código del `{componente}` trae líneas de salida "
                    f"({', '.join(sorted(prefijos))}); si es la respuesta que se pide, "
                    f"páselo por `sinSalida`, y si se muestra a propósito, `salida-ok`")
    return avisos


# --------------------------------------------- 25 · cotejo del pseudocódigo
# Las `//>` no las ejecuta nada: el pseudocódigo no es ejecutable. Las `#>` de
# Python del mismo bloque sí (regla 9), así que cotejarlas con ellas comprueba
# las del pseudocódigo. Medido el 2026-11-02, antes de escribir la regla: de 42
# bloques que declaran salida en los dos, 11 coincidían exactos, y las otras 31
# diferían solo en tres cosas, todas legítimas. Son las tres que normaliza
# `_salida_comparable`, y ninguna otra:
#   · la coma de miles de Python (`f"{x:,.0f}"`): «1,001,599.15» es 1001599.15.
#     Se quita solo entre un dígito y tres dígitos que no siguen, así que una
#     cifra distinta sigue siendo distinta;
#   · los espacios: esa coma ensancha las columnas de la tabla de amortización,
#     y `print(a, b)` separa con uno donde el pseudocódigo declara dos. Se
#     reducen a uno;
#   · el valor lógico: Python escribe True y False, y el pseudocódigo,
#     Verdadero y Falso.
# Normalizado así, quedaba un solo bloque, que difiere a propósito y está en
# COTEJO_DISTINTO. Prueba negativa del 2026-11-02, sobre copias del capítulo 5:
# «//> Meses: 14» en vez de 13 avisa, y también un dígito cambiado dentro de un
# saldo con miles; solo espacios de más, no. Con «Iguales» en vez de
# «Distintos», la excepción del capítulo 1 deja de valer y avisa.
COMA_DE_MILES = re.compile(r"(?<=\d),(?=\d{3}(?!\d))")

# Bloques que escriben cosas distintas a propósito, con lo que declara su
# pseudocódigo: si eso cambia, la excepción deja de valer y la regla avisa.
COTEJO_DISTINTO = {
    ("01_LPF_Introduccion.html", "SUMA_DECIMAL"): (
        ["Distintos"],
        "el pseudocódigo escribe el resultado de la comparación; Python muestra "
        "además la suma, 0.30000000000000004"),
    ("03_LPF_Control_Secuencial.html", "EJ_POTENCIAS"): (
        ["512"],
        "el pseudocódigo escribe la potencia; Python muestra además lo que da "
        "`2 ^ 3 ^ 2`, que allí no es la potencia: 3"),
    ("08_LPF_Funciones.html", "PASO_ARGUMENTOS"): (
        ["Por valor: deuda 1000000, nuevo 1050000",
         "Con Ref: deuda 1050000, nuevo 1050000",
         "Arreglo: primera cuota 0"],
        "el pseudocódigo elige cómo pasa un dato suelto, con `Ref` o sin él, como "
        "VBA con `ByRef` y `ByVal`; Python no elige, y su bloque solo tiene dos "
        "llamadas. Las tres salidas del pseudocódigo son las del VBA, que coteja "
        "`ejecutar_vba.py` en Excel"),
}


def _salida_comparable(linea):
    s = COMA_DE_MILES.sub("", linea)
    s = re.sub(r"\bTrue\b", "Verdadero", s)
    s = re.sub(r"\bFalse\b", "Falso", s)
    return " ".join(s.split())


def cotejo_del_pseudocodigo(ruta, texto):
    """Las salidas `//>` de cada bloque contra las `#>` de Python (regla 25)."""
    avisos = []
    salidas = {}
    for nombre, lang, codigo in ejecutar_salidas.bloques_de(ejecutar_salidas.cuerpo(texto)):
        if lang in ("pseudo", "python"):
            _, declaradas = ejecutar_salidas.separar(codigo, ejecutar_salidas.PREFIJO_SALIDA[lang])
            salidas.setdefault(nombre, {})[lang] = declaradas
    for nombre, d in salidas.items():
        pseudo, python = d.get("pseudo", []), d.get("python", [])
        if not pseudo:
            continue
        excepcion = COTEJO_DISTINTO.get((ruta.name, nombre))
        if excepcion and excepcion[0] == pseudo:
            continue
        if not python:
            avisos.append(f"{nombre}: el pseudocódigo declara salida y Python no; "
                          f"no hay con qué cotejarla")
            continue
        a = [_salida_comparable(x) for x in pseudo]
        b = [_salida_comparable(x) for x in python]
        if a == b:
            continue
        detalle = [f"{nombre}: las salidas del pseudocódigo no son las de Python, que sí se ejecutan"]
        for i in range(max(len(pseudo), len(python))):
            x = pseudo[i] if i < len(pseudo) else "(nada)"
            y = python[i] if i < len(python) else "(nada)"
            if (a[i] if i < len(a) else None) != (b[i] if i < len(b) else None):
                detalle.append(f"          //> «{x}»  ·  #> «{y}»")
        avisos.append("\n".join(detalle))
    return avisos


# ------------------------------------------------ 26 a 29 · fuentes y referencias
# Hasta el 2026-11-10 ningún capítulo tenía bibliografía y ninguna regla miraba
# fuentes. Las citas son `<Cita k>`, `<Fuente k>` y `<ChartFrame fuente>`; las
# entradas salen de Zotero a `_fuentes/referencias.json` y `estampar_referencias.py`
# las deja formateadas en una isla de JSON entre centinelas LP-REFS, después del
# script Babel. Todo lo que es leer —claves citadas, isla, huella, sello— vive en
# `fuentes.py`, que comparten el estampador y estas reglas: si cada uno leyera
# las citas a su manera, estamparían una cosa y verificarían otra.
#
# Las cuatro se probaron el 2026-11-10 sobre una copia del capítulo 1 con dos
# citas, un `<Referencias />` en su última lección y la isla estampada desde
# `pruebas_fuentes/` (las 29 reglas en verde con `--fuentes`), cambiando una
# cosa cada vez. Los capítulos reales no citan todavía: sin esa copia, las
# cuatro pasarían sin haber mirado nada.

class Fuentes:
    """`referencias.json` y el estilo, leídos una vez para todos los capítulos."""

    def __init__(self, directorio=None):
        self.directorio = Path(directorio) if directorio else fuentes.DIR_FUENTES
        self.error = None
        self.entradas, self.indice, self.sha_csl = [], {}, None
        try:
            self.entradas = fuentes.leer_referencias(self.directorio)
            self.indice = fuentes.por_clave(self.entradas)
            self.sha_csl = fuentes.sha_csl(self.directorio)
        except fuentes.ErrorFuentes as e:
            self.error = str(e)


def _citas_del_capitulo(texto):
    """(claves en orden, {clave: línea de su primera cita}, problemas de lectura)."""
    citas, problemas = fuentes.citas_de(texto)
    lineas = {}
    for pos, _componente, claves, _loc in citas:
        for c in claves:
            lineas.setdefault(c, linea_de(texto, pos))
    return list(lineas), lineas, [f"línea {linea_de(texto, pos)}: {msg}" for pos, msg in problemas]


def _recomendadas_del_capitulo(texto):
    """(claves en orden, {clave: línea}, problemas de lectura, [posición de cada lista])."""
    listas, problemas = fuentes.recomendadas_de(texto)
    lineas = {}
    for pos, claves in listas:
        for c in claves:
            lineas.setdefault(c, linea_de(texto, pos))
    return (list(lineas), lineas, [f"línea {linea_de(texto, pos)}: {msg}" for pos, msg in problemas],
            [pos for pos, _ in listas])


def _isla_del_capitulo(texto):
    """(bloque o None, error o None). El error es de forma: lo informa la 28."""
    try:
        return fuentes.leer_isla(texto), None
    except fuentes.ErrorFuentes as e:
        return None, str(e)


# ------------------------------------------------------ 26 · clave citada existe
# Negativas del 2026-11-10: «ficticio_autor2019» escrito «ficticio_autor2091»
# falla dos veces (no está en referencias.json ni en la isla); `k={clave}` falla
# por no ser literal; una segunda cita, a una clave que sí está en
# referencias.json, falla hasta que se vuelve a estampar; `k="a; b"` con `loc`
# falla por no decir de cuál de las dos es la página; `fuente={miFuente}` en un
# `ChartFrame` falla por lo mismo que `k={clave}`; y «Ficticio_Ley2009», con
# mayúsculas, falla por no ser una clave. Con los centinelas duplicados no dice
# nada de la isla: eso lo dice la 28, una sola vez.
#
# Desde `<ParaProfundizar>` la regla mira también las claves recomendadas, con
# las mismas tres exigencias y una más: que no estén citadas. Negativas del
# 2026-11-10, sobre una copia del capítulo 1 con sus dieciséis fuentes citadas
# y sus cinco recomendadas: «goldberg1991» escrito «goldberg1919» falla dos
# veces (no está en referencias.json ni entre las lecturas de la isla);
# `k={lecturas}` falla por no ser literal; una sexta clave, que sí está en
# referencias.json, falla hasta que se vuelve a estampar; añadir a `k` una
# clave que el capítulo cita falla por estar en las dos listas; `titulo="…"`
# falla, porque el título es fijo; una clave repetida dentro de `k` falla; y
# `<ParaProfundizar />` sin `k`, también.
def clave_citada_inexistente(texto, fnt):
    claves, lineas, problemas = _citas_del_capitulo(texto)
    recomendadas, lineas_rec, problemas_rec, _ = _recomendadas_del_capitulo(texto)
    problemas += problemas_rec
    isla, isla_ilegible = _isla_del_capitulo(texto)
    en_isla = isla["entradas"] if isla else {}
    _, lecturas_en_isla = fuentes.profundizar_de(isla)
    for c in claves:
        if c not in fnt.indice:
            problemas.append(f"línea {lineas[c]}: se cita «{c}», que no está en "
                             f"{fuentes.ARCHIVO_REFERENCIAS}; ¿falta en la colección de Zotero, "
                             f"o exportar con exportar_zotero.py?")
        # Una isla que no se pudo leer la denuncia la 28, una vez; decir además
        # de cada cita que «no está en la isla» taparía ese único mensaje.
        if c not in en_isla and not isla_ilegible:
            problemas.append(f"línea {lineas[c]}: se cita «{c}», que no está en la isla de "
                             f"referencias del capítulo; ejecute estampar_referencias.py")
    for c in recomendadas:
        if c in lineas:
            # No se sigue con la isla: el estampador se niega a escribirla así,
            # y decir además «no está entre las lecturas» manda a estampar algo
            # que no se puede estampar.
            problemas.append(f"línea {lineas_rec[c]}: <ParaProfundizar> recomienda «{c}», que el "
                             f"capítulo cita en la línea {lineas[c]}. Lo citado ya está en "
                             f"«Referencias»: quítela de `k`")
            continue
        if c not in fnt.indice:
            problemas.append(f"línea {lineas_rec[c]}: <ParaProfundizar> recomienda «{c}», que no "
                             f"está en {fuentes.ARCHIVO_REFERENCIAS}; ¿falta en la colección de "
                             f"Zotero, o exportar con exportar_zotero.py?")
        if c not in lecturas_en_isla and not isla_ilegible:
            problemas.append(f"línea {lineas_rec[c]}: <ParaProfundizar> recomienda «{c}», que no "
                             f"está entre las lecturas de la isla de referencias del capítulo; "
                             f"ejecute estampar_referencias.py")
    return problemas


# ------------------------------------------------------ 27 · referencias exactas
# La lista tiene que ser exactamente lo citado. Una entrada de más es una obra
# que el capítulo dice haber usado y no usa; y la lista en otra lección que la
# última es una cita que lleva a una página donde no está su entrada, porque
# `Cita` manda siempre a `'ultima'`. Negativas del 2026-11-10: sin
# `<Referencias />` falla; con dos falla; con el único en la primera lección
# falla; al quitar una de las dos citas sin volver a estampar falla, por la
# entrada que sobra; y una isla en un capítulo que no cita nada, también. Los
# cinco capítulos reales, sin citas y sin isla, pasan.
#
# Con `<ParaProfundizar>` la isla trae dos listas y cada una tiene que ser
# exacta. Negativas del 2026-11-10, sobre la misma copia del capítulo 1: quitar
# una clave de `k` sin volver a estampar falla, por la lectura que sobra en la
# isla; quitar el componente entero falla por las cinco; dos
# `<ParaProfundizar>` fallan; el único, puesto antes de `<Referencias />`,
# falla; puesto en la primera lección, falla; y borrar a mano una clave del
# `orden` de `profundizar` falla aquí —`orden` y `entradas` ya no traen lo
# mismo— además de romper el sello en la 28. En una copia del capítulo 2, que
# no cita nada, un `<ParaProfundizar>` solo en su última lección, estampado,
# pasa: recomendar no obliga a citar ni a tener `<Referencias />`.
def _ultima_leccion(limpio):
    """(nombre, inicio, fin) del componente de la última lección, o None."""
    m = re.search(r"const\s+curriculum\s*=\s*\[(.*?)\n\s*\];", limpio, re.S)
    if not m:
        return None
    componentes = re.findall(r"component:\s*([A-Za-z0-9_]+)", m.group(1))
    if not componentes:
        return None
    d = re.search(r"\n {8}const\s+" + componentes[-1] + r"\s*=", limpio)
    if not d:
        return None
    # Hasta la siguiente declaración con la sangría de las del capítulo.
    fin = re.compile(r"\n {8}(?:const|let|var|function)\s").search(limpio, d.end())
    return componentes[-1], d.start(), fin.start() if fin else len(limpio)


def referencias_inexactas(texto):
    claves, _lineas, _ = _citas_del_capitulo(texto)
    isla, _ = _isla_del_capitulo(texto)
    zona, base = fuentes.zona_de_contenido(texto)
    limpio = fuentes.sin_comentarios(zona)
    listas = [m.start() for m in re.finditer(r"<Referencias(?=[\s/>])", limpio)]
    recomendadas, _lineas_rec, _, _ = _recomendadas_del_capitulo(texto)
    # Las posiciones se toman del texto y no de `recomendadas_de`: un
    # `<ParaProfundizar />` sin claves no da ninguna lista, y sigue estando ahí.
    lecturas = [m.start() for m in re.finditer(r"<ParaProfundizar(?=[\s/>])", limpio)]
    problemas = []

    if isla is not None:
        en_isla = list(isla["entradas"])
        sobran = sorted(set(en_isla) - set(claves))
        if sobran:
            problemas.append(f"la isla de referencias trae {len(sobran)} entradas que el capítulo "
                             f"no cita: {', '.join(sobran)}; ejecute estampar_referencias.py")
        if sorted(isla["orden"]) != sorted(en_isla):
            problemas.append("en la isla de referencias, `orden` y `entradas` no traen las "
                             "mismas claves; ejecute estampar_referencias.py")
        orden_rec, lecturas_en_isla = fuentes.profundizar_de(isla)
        sobran = sorted(set(lecturas_en_isla) - set(recomendadas))
        if sobran:
            problemas.append(f"la isla de referencias trae {len(sobran)} lecturas que "
                             f"<ParaProfundizar> no recomienda: {', '.join(sobran)}; ejecute "
                             f"estampar_referencias.py")
        if sorted(map(str, orden_rec)) != sorted(lecturas_en_isla):
            problemas.append("en la isla de referencias, el `orden` y las `entradas` de "
                             "`profundizar` no traen las mismas claves; ejecute "
                             "estampar_referencias.py")

    ultima = _ultima_leccion(limpio)
    problemas += _lista_de_lecturas_mal_puesta(texto, base, lecturas, listas, ultima)

    if not claves:
        for pos in listas:
            problemas.append(f"línea {linea_de(texto, base + pos)}: hay un <Referencias /> y el "
                             f"capítulo no cita nada; la lista saldría vacía")
        return problemas

    if not listas:
        problemas.append(f"el capítulo cita {len(claves)} fuentes y no tiene <Referencias />: "
                         f"las citas no llevan a ninguna parte")
        return problemas
    if len(listas) > 1:
        donde = ", ".join(str(linea_de(texto, base + pos)) for pos in listas)
        problemas.append(f"hay {len(listas)} <Referencias /> (líneas {donde}) y debe haber uno: "
                         f"dos listas son dos elementos con el mismo id=\"ref-…\"")
        return problemas
    if ultima is None:
        problemas.append("no se encontró el componente de la última lección del `curriculum`: "
                         "no se pudo comprobar dónde está <Referencias />")
    elif not ultima[1] <= listas[0] < ultima[2]:
        problemas.append(f"línea {linea_de(texto, base + listas[0])}: <Referencias /> no está en "
                         f"`{ultima[0]}`, la última lección; las citas llevan a la última, y "
                         f"ahí no encontrarían su entrada")
    return problemas


def _lista_de_lecturas_mal_puesta(texto, base, lecturas, listas, ultima):
    """Lo que la 27 exige de `<ParaProfundizar>`: uno, al final, tras `<Referencias />`.

    Va donde un lector busca la bibliografía y debajo de ella, para que se lea
    en ese orden: primero de dónde salió lo que el capítulo afirma, después qué
    más se puede leer.
    """
    if not lecturas:
        return []
    if len(lecturas) > 1:
        donde = ", ".join(str(linea_de(texto, base + pos)) for pos in lecturas)
        return [f"hay {len(lecturas)} <ParaProfundizar> (líneas {donde}) y debe haber uno: la "
                f"lista de lecturas del capítulo es una sola"]
    pos = lecturas[0]
    linea = linea_de(texto, base + pos)
    problemas = []
    if ultima is None:
        if not listas:          # con <Referencias /> ya lo dice la propia 27, más abajo
            problemas.append("no se encontró el componente de la última lección del `curriculum`: "
                             "no se pudo comprobar dónde está <ParaProfundizar>")
    elif not ultima[1] <= pos < ultima[2]:
        problemas.append(f"línea {linea}: <ParaProfundizar> no está en `{ultima[0]}`, la última "
                         f"lección, que es donde el lector busca la bibliografía")
    if len(listas) == 1 and pos < listas[0]:
        problemas.append(f"línea {linea}: <ParaProfundizar> está antes de <Referencias /> (línea "
                         f"{linea_de(texto, base + listas[0])}) y va después: primero lo que el "
                         f"capítulo cita, luego lo que recomienda")
    return problemas


# ------------------------------------------------------------ 28 · bloque al día
# La isla es una copia: de `referencias.json`, pasada por pandoc. Como toda
# copia, envejece sin avisar —se corrige un año en Zotero, se exporta, y el
# capítulo sigue mostrando el anterior— y se puede retocar a mano. La `huella`
# resume lo que entró y el `sello` lo que salió, y los dos se recalculan aquí
# sin pandoc. Negativas del 2026-11-10: cambiar una palabra de una entrada de
# la isla rompe el sello; cambiar el año de esa obra en una copia de
# `referencias.json`, o un byte de una copia de `apa-es.csl`, rompe la huella;
# duplicar el centinela LP-REFS INICIO falla; y mover la isla dentro del script
# Babel, también. Lo que la huella y el sello no ven —una isla retocada a mano
# con el sello vuelto a calcular— lo ve `--con-pandoc`, que la formatea otra vez:
# un «2.ª ed.» cambiado por «3.ª ed.» y sellado de nuevo pasa sin la opción y
# falla con ella. Y un `<em>` escrito sin escapar, con el JSON intacto, falla
# por no estar escrita como la escribe el estampador.
#
# La versión 2 del formato añade `profundizar`, y la huella y el sello lo
# cubren. Negativas del 2026-11-10, sobre la copia del capítulo 1 con sus cinco
# lecturas: cambiar una palabra de una lectura en la isla rompe el sello;
# cambiar el año de `goldberg1991` en una copia de `referencias.json` rompe la
# huella, aunque el capítulo no la cite; pasar una clave de `k` a una `<Cita>`
# —sin tocar referencias.json— la rompe también, porque entran los dos
# conjuntos por separado; quitar `profundizar` de la isla y volver a sellarla
# falla por no traerlo; poner `"v": 1` falla por la versión; una lectura con
# `autor` y `anio` de más falla; y, con `--con-pandoc`, «(3.ª ed.)» cambiado
# por «(4.ª ed.)» en una lectura y sellado de nuevo falla diciendo cuál.
def bloque_desactualizado(ruta, texto, fnt, con_pandoc=False):
    """(problemas, avisos) de la isla de referencias del capítulo."""
    isla, error = _isla_del_capitulo(texto)
    if error:
        return [error], []
    if isla is None:
        return [], []
    problemas, avisos = [], []

    mal_puesta = fuentes.isla_bien_puesta(texto)
    if mal_puesta:
        problemas.append(mal_puesta)
    if isla.get("v") != fuentes.VERSION:
        problemas.append(f"la isla de referencias es de la versión {isla.get('v')} del formato "
                         f"y este verificador lee la {fuentes.VERSION}; ejecute estampar_referencias.py")
        return problemas, avisos
    for clave, entrada in isla["entradas"].items():
        campos = entrada if isinstance(entrada, dict) else {}
        if not all(isinstance(campos.get(c), str) and campos.get(c)
                   for c in ("autor", "anio", "html", "plano")):
            problemas.append(f"la entrada «{clave}» de la isla no trae autor, anio, html y plano")
        elif not all(fuentes.solo_etiquetas_permitidas(campos[c]) for c in ("autor", "anio", "html")):
            problemas.append(f"la entrada «{clave}» de la isla trae etiquetas distintas de "
                             f"em, i, sup, sub y a[href]")
    lecturas = isla.get("profundizar")
    if not (isinstance(lecturas, dict) and set(lecturas) == {"orden", "entradas"}
            and isinstance(lecturas["orden"], list) and isinstance(lecturas["entradas"], dict)):
        problemas.append("la isla de referencias no trae `profundizar` con su `orden` y sus "
                         "`entradas` (y nada más); ejecute estampar_referencias.py")
    else:
        for clave, entrada in lecturas["entradas"].items():
            campos = entrada if isinstance(entrada, dict) else {}
            if set(campos) != {"html", "plano"} or not all(isinstance(v, str) and v for v in campos.values()):
                problemas.append(f"la lectura «{clave}» de la isla no trae exactamente html y plano")
            elif not fuentes.solo_etiquetas_permitidas(campos["html"]):
                problemas.append(f"la lectura «{clave}» de la isla trae etiquetas distintas de "
                                 f"em, i, sup, sub y a[href]")
    if fuentes.sello(isla) != isla.get("sello"):
        problemas.append("la isla de referencias se editó a mano: su sello no corresponde a su "
                         "contenido. Las entradas se corrigen en Zotero; después, "
                         "exportar_zotero.py y estampar_referencias.py")
    tramo = fuentes.tramo_isla(texto)
    if texto[tramo[0]:tramo[1]] != fuentes.texto_de_isla(isla):
        problemas.append("la isla de referencias no está escrita como la escribe "
                         "estampar_referencias.py (sangría, orden de los campos o un `<` sin "
                         "escapar); vuelva a estamparla")

    claves, _lineas, ilegibles = _citas_del_capitulo(texto)
    recomendadas, _lineas_rec, ilegibles_rec, _ = _recomendadas_del_capitulo(texto)
    faltan = [c for c in claves + recomendadas if c not in fnt.indice]
    en_las_dos = [c for c in recomendadas if c in claves]
    if fnt.error:
        avisos.append(f"referencias — {fnt.error}: no se pudo recalcular la huella de la isla")
    elif faltan or ilegibles or ilegibles_rec or en_las_dos:
        pass                    # ya lo dice la regla 26; sin esas entradas no hay huella que comparar
    elif fuentes.huella([fnt.indice[c] for c in claves], fnt.sha_csl,
                        entradas_recomendadas=[fnt.indice[c] for c in recomendadas]) != isla.get("huella"):
        problemas.append(f"la isla de referencias está desactualizada: cambió alguna fuente "
                         f"citada o recomendada en {fuentes.ARCHIVO_REFERENCIAS}, el estilo "
                         f"{fuentes.ARCHIVO_CSL}, el conjunto de citas o el de "
                         f"<ParaProfundizar>. Ejecute estampar_referencias.py")
    elif con_pandoc:
        import estampar_referencias
        try:
            esperado = estampar_referencias.bloque_para(texto, fnt.entradas, fnt.directorio)[0]
        except estampar_referencias.SinPandoc as e:
            avisos.append(f"referencias — {e}: no se pudo volver a formatear la isla")
        except (estampar_referencias.Fallo, fuentes.ErrorFuentes) as e:
            problemas.append(f"al volver a formatear la isla con pandoc: {e}")
        else:
            if esperado != isla:
                lecturas_hoy, lecturas_isla = fuentes.profundizar_de(esperado)[1], fuentes.profundizar_de(isla)[1]
                distintas = sorted([c for c in esperado["entradas"]
                                    if esperado["entradas"][c] != isla["entradas"].get(c)]
                                   + [c for c in lecturas_hoy if lecturas_hoy[c] != lecturas_isla.get(c)])
                problemas.append("la isla de referencias no es la que pandoc produce hoy"
                                 + (f" (difieren: {', '.join(distintas)})" if distintas else
                                    " (difiere el orden)")
                                 + "; ejecute estampar_referencias.py")
    return problemas, avisos


# ----------------------------------------------------------- 29 · entrada verificable
# Corre una vez, sobre `referencias.json`, como la 13 sobre la plantilla. Una
# entrada sin autor o sin título no se puede citar; una sin DOI, ISBN ni URL no
# se puede ir a buscar; y una página web sin fecha de consulta no dice qué
# versión se leyó. La lista blanca es lo único que impide que un resumen o una
# nota de lectura del docente acabe en un repositorio público. Negativas del
# 2026-11-10, sobre copias de `pruebas_fuentes/`: quitar `author` falla; quitar
# el ISBN del libro falla; quitar `accessed` de la página web falla (y no de la
# que tiene DOI); añadir `abstract` falla; repetir una clave falla; desordenar
# las entradas falla; y sin `referencias.json` en la carpeta, también. La isla
# de la demo se probó igual: cambiar un año del accesorio sin volver a ejecutar
# `estampar_referencias.py --demo` falla aquí, antes de mirar ningún capítulo.
#
# Desde ese mismo día, con la bibliografía del curso ya exportada, lo que falta
# para verificar una entrada —autor, título, identificador, fecha de consulta—
# solo falla si algún capítulo la cita. `becerra1996` es un libro impreso sin
# ISBN que está en el syllabus y que nadie cita: bloquear por él era obligar a
# sacarlo de la bibliografía o a inventarle un identificador. Lo que se publica
# tal cual —la clave, la lista blanca, el orden, los repetidos— falla siempre.
# Negativas del 2026-11-10: `becerra1996` sin citar avisa y no falla; citado en
# una copia del capítulo 1, falla; un `abstract` en esa misma entrada, sin
# citarla, falla igual; `psf2026flotante`, que sí se cita, falla al quitarle el
# autor; y una página web que nadie cita avisa al quitarle la fecha de consulta.
#
# Recomendar una obra en «Para profundizar» cuenta como citarla para esta
# regla: es mandar al lector a buscarla, y sin DOI, ISBN ni URL no tiene por
# dónde. Negativas del 2026-11-10: `becerra1996` añadida al `k` del capítulo 1
# falla diciendo que se recomienda; `joyanes2003`, que está en ese `k`, falla
# al quitarle el ISBN en una copia de referencias.json, y con el ISBN puesto
# pasa.
def claves_usadas_en_el_material(rutas):
    """(citadas, recomendadas) en algún capítulo: los del material y los que se verifican."""
    citadas, recomendadas = set(), set()
    for ruta in set(MATERIAL.glob("[0-9][0-9]_LPF_*.html")) | set(rutas):
        try:
            texto = Path(ruta).read_text(encoding="utf-8")
        except OSError:
            continue
        citadas.update(fuentes.claves_citadas(texto))
        recomendadas.update(fuentes.claves_recomendadas(texto))
    return citadas, recomendadas


def entradas_no_verificables(fnt, citadas=frozenset(), recomendadas=frozenset()):
    """(problemas, avisos) de `referencias.json`."""
    if fnt.error:
        return [fnt.error], []
    problemas, avisos = [], []
    for clave, problema, clase in fuentes.problemas_del_archivo(fnt.entradas):
        if clase == "forma":
            problemas.append(f"{clave}: {problema}")
        elif clave in citadas:
            problemas.append(f"{clave}: {problema} — y se cita")
        elif clave in recomendadas:
            problemas.append(f"{clave}: {problema} — y se recomienda en «Para profundizar»")
        else:
            avisos.append(f"{clave}: {problema} (nadie la cita todavía)")
    return problemas, avisos


# ------------------------------------------------------------ 31 · afirmación leída
# La isla dice cómo se escribe una referencia; no dice que alguien haya leído lo
# que se le atribuye. Eso está en el vault, que es privado: una nota por
# afirmación, con el pasaje de la fuente. `registrar_afirmaciones.py` saca de
# ahí lo que puede publicarse —qué pasaje del capítulo, qué fuente, qué lugar
# de ella, quién lo leyó y cuándo, y el sha256 del extracto— a
# `_fuentes/afirmaciones/NN.yaml`, y esta regla lo cruza con el capítulo.
#
# Negativas del 2026-11-10, sobre una copia del capítulo 1 con sus seis citas,
# la isla y una copia del registro: cambiar `loc="cap. 15"` por `loc="cap. 14"`
# falla, porque nadie leyó ese capítulo; una séptima cita, a una fuente que
# está en referencias.json y estampada, falla por no tener fila; cambiar en el
# texto «tiene 53 bits de precisión» por «tiene 52…» falla, porque el ancla ya
# no está; vaciar `leido.fecha` de una fila falla; borrar el registro falla;
# añadirle a una fila un campo `extracto` falla, y con razón: es lo único que
# no puede publicarse. Quitar una cita y dejar su fila avisa y no falla. Y
# `loc` con espacio duro pasa contra el «cap. 15» del registro. Un registro
# retocado a mano —un valor sin comillas— falla diciendo en qué línea; y un
# ancla que solo queda dentro de un comentario del capítulo no cuenta.
#
# La regla nació fallando: al escribir el piloto, un salto de renglón quedó en
# medio de «guarda los importes como enteros con escala» y el ancla dejó de
# encontrarse, con el texto intacto. Por eso los saltos se igualan a un espacio
# antes de buscar, y un ancla partida entre dos renglones pasa.
#
# Las obras de `<ParaProfundizar>` no entran: la regla parte de `citas_de`, y
# recomendar no es citar. Negativas del 2026-11-10: el capítulo 1 pasa con sus
# cinco lecturas sin ninguna fila; una fila escrita para una de ellas avisa
# —«que el capítulo ya no cita»— y no falla; y esa misma obra, sacada de `k` y
# puesta en una `<Cita>`, falla como cualquier cita sin fila.
def afirmaciones_sin_registro(ruta, texto, fnt):
    """(problemas, avisos) del cruce entre las citas del capítulo y su registro."""
    citas, ilegibles = fuentes.citas_de(texto)
    pares, en_frase = {}, {}
    for pos, componente, claves, loc in citas:
        for c in claves:
            par = (c, fuentes.sin_espacio_duro(loc))
            pares.setdefault(par, linea_de(texto, pos))
            if componente == "Cita":      # una frase, no la procedencia de una figura
                en_frase.setdefault(par, linea_de(texto, pos))
    nn = fuentes.numero_de_capitulo(ruta.name)
    if nn is None:
        return [], ([f"afirmaciones — «{ruta.name}» no empieza por el número del capítulo: no "
                     f"se sabe qué registro le corresponde y no se comprobó"] if pares else [])
    try:
        filas = fuentes.leer_registro(nn, fnt.directorio)
    except fuentes.ErrorFuentes as e:
        return [str(e)], []
    nombre = f"{fuentes.DIR_AFIRMACIONES}/{nn}.yaml"
    if filas is None:
        if not pares:
            return [], []
        return [f"el capítulo cita {len(pares)} pasajes y no existe {nombre}: no hay constancia "
                f"de que nadie los haya leído. Ejecute registrar_afirmaciones.py"], []

    problemas, avisos = [], []
    zona, _ = fuentes.zona_de_contenido(texto)
    # El ancla es texto literal del capítulo, salvo por dónde se parte el
    # renglón: eso no lo ve quien lee (ver `sin_saltos`).
    limpio = fuentes.sin_saltos(fuentes.sin_comentarios(zona))
    permitidos = set(fuentes.CAMPOS_FILA) | {"leido", "extracto_sha256", "respaldo"}
    respaldados, vistos = set(), set()
    for f in filas:
        ident = f.get("id") or "(sin id)"
        if ident in vistos:
            problemas.append(f"{nombre}: el id «{ident}» está repetido")
        vistos.add(ident)
        de_mas = sorted(set(f) - permitidos)
        if de_mas:
            problemas.append(f"{nombre}, fila {ident}: trae campos que el registro no lleva "
                             f"({', '.join(de_mas)}). El extracto de la fuente no se publica: "
                             f"vuelva a generarlo con registrar_afirmaciones.py")
        if not re.fullmatch(r"[0-9a-f]{64}", str(f.get("extracto_sha256", ""))):
            problemas.append(f"{nombre}, fila {ident}: `extracto_sha256` no es un sha256")
        leido = f.get("leido") if isinstance(f.get("leido"), dict) else {}
        leida = all(str(leido.get(c, "")).strip() for c in fuentes.CAMPOS_LEIDO)
        if not leida:
            problemas.append(f"{nombre}, fila {ident}: no dice quién leyó el pasaje, cuándo y "
                             f"por qué medio (`leido`)")
        ancla = str(f.get("ancla", ""))
        if not ancla.strip():
            problemas.append(f"{nombre}, fila {ident}: no tiene `ancla`")
        elif fuentes.sin_saltos(ancla) not in limpio:
            problemas.append(f"{nombre}, fila {ident}: su ancla «{ancla}» ya no está en el "
                             f"capítulo. El texto que se respaldó con «{f.get('clave')}» cambió: "
                             f"hay que volver a leerlo contra la fuente y actualizar la nota")
        par = (f.get("clave"), fuentes.sin_espacio_duro(f.get("loc", "")))
        respaldo = f.get("respaldo", "texto")
        if respaldo not in fuentes.RESPALDOS:
            problemas.append(f"{nombre}, fila {ident}: `respaldo` es «{respaldo}» y solo puede "
                             f"ser {' o '.join(fuentes.RESPALDOS)}")
        elif respaldo == "imagen" and par in en_frase:
            # Lo que se cotejó contra un dibujo no lo leyó el verificador de citas.
            # Vale para decir de dónde sale una figura; una frase necesita un pasaje.
            problemas.append(f"línea {en_frase[par]}: un <Cita> se apoya en la fila {ident} de "
                             f"{nombre}, que se cotejó contra una imagen de la fuente y no contra "
                             f"un pasaje. Eso solo respalda la procedencia de una figura "
                             f"(<Fuente>): la frase necesita su propia fila, con texto")
        if par in pares:
            if leida:
                respaldados.add(par)
        else:
            avisos.append(f"afirmaciones — {nombre}, fila {ident}: respalda «{par[0]}"
                          f"{', ' + par[1] if par[1] else ''}», que el capítulo ya no cita")
    for (clave, loc), linea in sorted(pares.items(), key=lambda x: x[1]):
        if (clave, loc) not in respaldados:
            problemas.append(f"línea {linea}: se cita «{clave}{', ' + loc if loc else ''}» y ninguna "
                             f"fila leída de {nombre} lo respalda: no hay constancia de que "
                             f"alguien haya ido a ese pasaje")
    return problemas, avisos


# ----------------------------------- 30 y 32 · figuras y menciones sin fuente
# Las dos viven en `comprobar_fuentes.js`, por lo mismo que la 21: hay que saber
# qué es texto y qué es código, y qué elemento envuelve a cuál. Y las dos son
# avisos resumidos en una línea por capítulo: el día que se escribieron había
# 67 figuras sin fuente y 8 menciones en los cinco capítulos, y ochenta líneas
# de aviso son ochenta líneas que nadie lee. Lo revisado se calla con
# `fuente-ok` y el motivo, en su línea o en la anterior.
#
# Negativas del 2026-11-10, sobre una copia del capítulo 1: su `ChartFrame` sin
# `fuente` avisa y con `fuente={{ propia: true }}` deja de avisar; una tabla
# avisa y con un `<Fuente propia />` detrás de su envoltorio deja de avisar;
# «La Superintendencia Financiera certifica la tasa de usura» en un párrafo
# avisa dos veces, con un `<Cita>` en el mismo párrafo no avisa, dentro de un
# `<Ilustrativo>` tampoco, y con `fuente-ok` en la línea anterior tampoco;
# «mediante» y «aviso» no cuentan como DIAN ni ISO.
#
# Negativas del 2026-11-17, sobre una copia del capítulo 4, al ampliar el léxico
# de la 32: «la norma llama…», «La ley manda…», «la regulación colombiana» y
# «4 UVT» en un párrafo avisan; con un `<Cita>` en el párrafo, dentro de un
# `<Ilustrativo>` o con `fuente-ok` en la línea anterior, no; «la ley de Moore»,
# «las leyes de De Morgan», «normalmente» y «la normativa» no cuentan.
NOMBRES_DE_FIGURA = {"ChartFrame": "gráficas", "table": "tablas", "figure": "figuras", "svg": "diagramas"}


def fuentes_sin_declarar(ruta):
    """Los avisos de las reglas 30 y 32, una línea por regla."""
    guion = Path(__file__).resolve().parent / "comprobar_fuentes.js"
    if not guion.exists():
        return ["fuentes — falta _plantilla/comprobar_fuentes.js, no se comprobaron las reglas 30 y 32"]
    try:
        r = subprocess.run(["node", str(guion), str(ruta)], capture_output=True, text=True, timeout=180)
    except (FileNotFoundError, subprocess.TimeoutExpired):
        return ["fuentes — no se pudo ejecutar Node, no se comprobaron las reglas 30 y 32"]
    if r.returncode == 0:
        return []
    if r.returncode == 2:
        return [f"fuentes — no se pudieron comprobar las reglas 30 y 32: {(r.stderr or r.stdout).strip()[:200]}"]
    figuras, menciones = [], []
    for linea in r.stdout.splitlines():
        partes = linea.split(":", 4)
        if len(partes) == 5 and partes[2] == "30":
            figuras.append((partes[1], partes[3]))
        elif len(partes) == 5 and partes[2] == "32":
            menciones.append((partes[1], partes[4]))
    avisos = []
    if figuras:
        por_clase = {}
        for _linea, clase in figuras:
            por_clase[clase] = por_clase.get(clase, 0) + 1
        desglose = ", ".join(f"{n} {NOMBRES_DE_FIGURA.get(c, c)}" for c, n in sorted(por_clase.items()))
        lineas = ", ".join(l for l, _ in figuras[:12]) + (f" y {len(figuras) - 12} más" if len(figuras) > 12 else "")
        avisos.append(f"figura sin fuente — {len(figuras)} no dicen de dónde salen sus datos "
                      f"({desglose}), en las líneas {lineas}. Va `fuente` en el ChartFrame o un "
                      f"<Fuente> a continuación; lo revisado se calla con «fuente-ok»")
    if menciones:
        lista = "; ".join(f"línea {l}, «{t}»" for l, t in menciones[:8]) \
            + (f"; y {len(menciones) - 8} más" if len(menciones) > 8 else "")
        avisos.append(f"entidad o norma sin cita — {len(menciones)} menciones sin <Cita> en su "
                      f"párrafo ni <Ilustrativo>: {lista}")
    return avisos


def isla_de_la_demo():
    """Las reglas 26 a 28 sobre `lp-base.html`, con las fuentes de `pruebas_fuentes/`.

    La isla de la plantilla la genera `estampar_referencias.py --demo` y
    `ensamblar.py` solo la copia. La regla 13 ve que la copia sea fiel; esto ve
    que lo copiado siga al día con `lp-demo.jsx`, el accesorio y el estilo.
    """
    fnt = Fuentes(fuentes.DIR_PRUEBAS)
    if fnt.error:
        return [fnt.error]
    texto = BASE.read_text(encoding="utf-8")
    problemas = clave_citada_inexistente(texto, fnt) + referencias_inexactas(texto)
    p28, a28 = bloque_desactualizado(BASE, texto, fnt)
    return problemas + p28 + a28


def jsx_compila(ruta):
    """El bloque `text/babel` del capítulo compila de verdad.

    Vive en `comprobar_jsx.js` porque necesita el mismo analizador que el
    navegador —@babel/core con preset-react—, y ahí está explicado por qué
    existe: dos veces en una sola auditoría un editor rompió la sintaxis y las
    catorce reglas anteriores dieron verde mientras el capítulo salía en blanco.

    Devuelve (problemas, avisos). Si falta Node o Babel avisa, no falla: no es
    lo mismo «está mal» que «no se pudo comprobar».
    """
    guion = Path(__file__).resolve().parent / "comprobar_jsx.js"
    if not guion.exists():
        return [], ["jsx — falta _plantilla/comprobar_jsx.js, no se pudo comprobar"]
    try:
        r = subprocess.run(["node", str(guion), str(ruta)],
                           capture_output=True, text=True, timeout=180)
    except (FileNotFoundError, subprocess.TimeoutExpired):
        return [], ["jsx — no se pudo ejecutar Node, no se comprobó la sintaxis"]
    salida = (r.stderr or r.stdout).strip()
    if r.returncode == 0:
        return [], []
    if r.returncode == 2:
        return [], [f"jsx — no se pudo comprobar: {salida}"]
    return [f"jsx — {l}" for l in salida.splitlines() if l.strip()], []


def cifras_partibles(ruta):
    """Ninguna cifra de la prosa se puede partir entre dos renglones (regla 21).

    Vive en `comprobar_cifras.js` por la misma razón que la regla 15: hay que
    saber qué es prosa y qué es código, y eso solo lo sabe el analizador. Un
    espacio duro en un bloque de código sería un error de sintaxis al copiarlo.

    Devuelve (problemas, avisos), con un problema por cifra.
    """
    guion = Path(__file__).resolve().parent / "comprobar_cifras.js"
    if not guion.exists():
        return [], ["cifras — falta _plantilla/comprobar_cifras.js, no se pudo comprobar"]
    try:
        r = subprocess.run(["node", str(guion), str(ruta)],
                           capture_output=True, text=True, timeout=180)
    except (FileNotFoundError, subprocess.TimeoutExpired):
        return [], ["cifras — no se pudo ejecutar Node, no se comprobó"]
    if r.returncode == 0:
        return [], []
    if r.returncode == 2:
        return [], [f"cifras — no se pudo comprobar: {(r.stderr or r.stdout).strip()}"]
    lineas = [l.split(":", 1)[1] for l in r.stdout.splitlines() if ":" in l]
    if not lineas:
        return [f"cifras — {(r.stderr or r.stdout).strip()}"], []
    return ([f"cifra que se puede partir en la línea {l}" for l in lineas[:8]] +
            ([f"cifras — {len(lineas) - 8} más; las arregla "
              f"`node _plantilla/comprobar_cifras.js --corregir {ruta.name}`"]
             if len(lineas) > 8 else [])), []


# ------------------------------------------------------ 34 · th con su scope
# El 2026-12-29 ningún encabezado de los capítulos 1, 2, 3, 5 y 6 decía si era
# de columna o de fila: el lector de pantalla tiene que adivinarlo, y en las
# filas suele no acertar. Se mira el archivo entero, librería incluida. No ve un
# encabezado escrito como `td`, ni una tabla sin ningún `th`.
# Prueba negativa del 2026-12-29: sobre una copia del capítulo 1, quitar un
# `scope` falla; con `<thead>` intacto, no dice nada.
def th_sin_scope(texto):
    limpio = re.sub(r"/\*.*?\*/", lambda c: re.sub(r"[^\n]", " ", c.group(0)), texto, flags=re.S)
    return [f"línea {linea_de(texto, m.start())}: `<th>` sin `scope`; ponga "
            f'scope="col" en los de columna y scope="row" en los de fila'
            for m in re.finditer(r"<th(?=[\s>/])(?![^>]*\bscope=)", limpio)]


def verificar(ruta, hash_base, revisar_cuota=True, con_salidas=False, fnt=None, con_pandoc=False):
    texto = ruta.read_text(encoding="utf-8")
    fnt = fnt or Fuentes()
    cuerpo = cuerpo_capitulo(texto)
    desplazamiento = max(texto.find(MARCA_FIN), 0)
    problemas, avisos = [], []

    # 1 · deriva
    core, err = bloque_core(texto, ruta)
    if err:
        problemas.append(err)
    else:
        h = hashlib.sha256(core.encode("utf-8")).hexdigest()
        if h != hash_base:
            problemas.append(
                f"el bloque LP-CORE difiere de lp-base.html\n"
                f"        capítulo {h[:12]}…  base {hash_base[:12]}…\n"
                f"        corrija lp-core-extra.jsx y regenere, no edite el capítulo a mano"
            )

    # 2 · cuota de ejercicios
    conteo = contar_ejercicios(cuerpo)
    if revisar_cuota:
        for tipo, (lo, hi) in CUOTA.items():
            n = conteo[tipo]
            if n < lo:
                destino = problemas if tipo in OBLIGATORIOS else avisos
                destino.append(f"{tipo}: hay {n}, se esperan al menos {lo}")
            elif n > hi:
                avisos.append(f"{tipo}: hay {n}, la cuota sugiere máximo {hi}")

    # 3 · componentes sin definir
    faltantes = componentes_sin_definir(texto, cuerpo)
    if faltantes:
        problemas.append(f"componentes usados pero no definidos: {', '.join(faltantes)}")

    # 4 · CodeTabs completos
    for f in codetabs_incompletos(texto, cuerpo):
        problemas.append(f"CodeTabs incompleto — {f}")

    # 5 · motivación de apertura en cada sección
    for f in secciones_sin_motivacion(cuerpo):
        problemas.append(f"sección sin motivación — {f}")

    # 6 · coherencia de los ejercicios multilingües
    for f in ejercicios_multilingues_mal(texto, cuerpo):
        problemas.append(f"ejercicio multilingüe — {f}")

    # 7 · la salida va dentro del bloque, con el prefijo de su lenguaje
    for f in salida_mal_puesta(cuerpo):
        problemas.append(f"salida — {f}")

    # 8 · el texto del E3 no cita líneas que solo valen en un lenguaje
    for f in textos_de_detectaerror_mal(texto, cuerpo):
        problemas.append(f"texto por lenguaje — {f}")

    # 9 · la salida declarada es la que el código produce (lenta: opt-in)
    if con_salidas:
        p9, a9, _ = ejecutar_salidas.auditar(ruta)
        problemas += [f"salida ejecutada — {f}" for f in p9]
        avisos += [f"salida ejecutada — {f}" for f in a9]

    # 10 · ningún color tenue usado como texto sin confirmar
    for f in contraste_dudoso(texto, cuerpo, desplazamiento):
        avisos.append(f"contraste — {f}")

    # 11 · ningún enunciado pide escribir un programa desde cero
    for f in pide_escribir_programa(texto, cuerpo, desplazamiento):
        problemas.append(f"enunciado — {f}")

    # 12 · ninguna pregunta con varias respuestas correctas es inacertable
    for f in preguntas_imposibles(texto, cuerpo, desplazamiento):
        problemas.append(f"pregunta imposible — {f}")
    for f in etiqueta_multiple_a_mano(texto, cuerpo, desplazamiento):
        avisos.append(f"pregunta — {f}")

    # 14 · la clave no está siempre en la misma letra dentro de un `Quiz`
    for f in clave_siempre_en_el_mismo_sitio(texto, cuerpo, desplazamiento):
        problemas.append(f"clave previsible — {f}")

    # 15 · el bloque JSX compila de verdad
    p15, a15 = jsx_compila(ruta)
    problemas += p15
    avisos += a15

    # 16 · la clave tampoco se concentra en una letra en todo el capítulo
    for f in clave_previsible_en_el_capitulo(texto, cuerpo, desplazamiento):
        problemas.append(f"clave previsible — {f}")

    # 17 · la clave no se delata por ser mucho más larga
    for f in clave_mas_larga(texto, cuerpo, desplazamiento):
        avisos.append(f"clave larga — {f}")

    # 18 · el cuestionario no repite una opción ya vista en el capítulo
    for f in opcion_repetida(texto, cuerpo, desplazamiento):
        avisos.append(f"pregunta repetida — {f}")

    # 19 · el cuestionario cubre todas las secciones (avisa si no lo declara)
    p19, a19 = cobertura_del_cuestionario(texto, cuerpo, desplazamiento)
    problemas += [f"cobertura — {f}" for f in p19]
    avisos += [f"cobertura — {f}" for f in a19]

    # 20 · el head es el del capítulo 1, salvo el título y la descripción
    desfase_head = head_desactualizado(texto)
    if desfase_head:
        problemas.append(f"head — {desfase_head}")

    # 21 · ninguna cifra de la prosa se parte entre renglones
    p21, a21 = cifras_partibles(ruta)
    problemas += p21
    avisos += a21

    # 22 · el almacenamiento se toca solo a través de LP-CORE
    for f in almacenamiento_directo(texto, cuerpo, desplazamiento):
        problemas.append(f"almacenamiento — {f}")

    # 23 · el App es el de la plantilla
    desfase_app = app_desactualizado(texto)
    if desfase_app:
        problemas.append(f"App — {desfase_app}")

    # 24 · todo E3 pide anticipar la consecuencia
    for f in e3_sin_consecuencia(texto, cuerpo, desplazamiento):
        problemas.append(f"E3 — {f}")

    # 25 · las salidas del pseudocódigo dicen lo mismo que las de Python (aviso)
    for f in cotejo_del_pseudocodigo(ruta, texto):
        avisos.append(f"cotejo — {f}")

    # 26 · toda clave citada es literal, está en referencias.json y en la isla
    for f in clave_citada_inexistente(texto, fnt):
        problemas.append(f"cita — {f}")

    # 27 · la isla trae lo citado y nada más; un único <Referencias /> al final
    for f in referencias_inexactas(texto):
        problemas.append(f"referencias — {f}")

    # 28 · la isla es la que el estampador escribiría hoy
    p28, a28 = bloque_desactualizado(ruta, texto, fnt, con_pandoc)
    problemas += [f"referencias — {f}" for f in p28]
    avisos += a28

    # 31 · cada pasaje citado tiene constancia de lectura, y su ancla sigue ahí
    p31, a31 = afirmaciones_sin_registro(ruta, texto, fnt)
    problemas += [f"afirmaciones — {f}" for f in p31]
    avisos += a31

    # 33 · el código de una traza o de un comparador no trae su salida (aviso)
    for f in ejercicio_con_su_salida(texto, cuerpo, desplazamiento):
        avisos.append(f"salida a la vista — {f}")

    # 34 · todo encabezado de tabla dice si es de columna o de fila
    for f in th_sin_scope(texto):
        problemas.append(f"tabla — {f}")

    # 30 y 32 · figuras sin fuente, y entidades o normas sin cita (avisos)
    avisos += fuentes_sin_declarar(ruta)

    total = sum(conteo.values())
    resumen = " ".join(f"{t}:{conteo[t]}" for t in sorted(conteo))
    return problemas, avisos, total, resumen


def main():
    # Una opción que no se conoce no se ignora: `--con-salida`, sin la ese,
    # daba verde sin haber ejecutado nada, y un `--fuente DIR` mal escrito
    # tomaría DIR por un capítulo y verificaría contra las fuentes de verdad.
    banderas = {"--sin-cuota", "--con-salidas", "--con-pandoc"}
    args, opciones, malas = [], {}, []
    argv = sys.argv[1:]
    i = 0
    while i < len(argv):
        a = argv[i]
        nombre, _, pegado = a.partition("=")
        if not a.startswith("--"):
            args.append(a)
        elif a in banderas:
            opciones[a] = True
        elif nombre == "--fuentes" and pegado:
            opciones[nombre] = pegado
        elif a == "--fuentes" and i + 1 < len(argv) and not argv[i + 1].startswith("--"):
            opciones[a] = argv[i + 1]
            i += 1
        else:
            malas.append(a)
        i += 1
    if malas:
        print(__doc__.strip().split("Uso:")[1].split("Las reglas 15")[0].rstrip(), file=sys.stderr)
        print(f"\n{ROJO}ERROR{FIN}: opción desconocida o sin valor {', '.join(malas)}; "
              f"no se verificó nada.", file=sys.stderr)
        return 2
    revisar_cuota = "--sin-cuota" not in opciones
    con_salidas = "--con-salidas" in opciones
    con_pandoc = "--con-pandoc" in opciones
    fnt = Fuentes(opciones.get("--fuentes"))

    if not BASE.exists():
        print(f"{ROJO}ERROR{FIN}: falta {BASE}. Ejecute antes ensamblar.py.", file=sys.stderr)
        return 1

    core_base, err = bloque_core(BASE.read_text(encoding="utf-8"), BASE)
    if err:
        print(f"{ROJO}ERROR{FIN}: {err}", file=sys.stderr)
        return 1
    hash_base = hashlib.sha256(core_base.encode("utf-8")).hexdigest()

    # 13 · la plantilla está al día con sus fuentes. Se comprueba antes que
    # nada: si falla, el hash de referencia es el de una librería vieja y todo
    # lo que venga después mide contra el patrón equivocado.
    desfase = plantilla_desactualizada()
    if desfase:
        print(f"{ROJO}FALLA{FIN} _plantilla/lp-base.html")
        print(f"        {ROJO}✗{FIN} {desfase}")
        return 1

    # La isla de la demo, con su accesorio. Va junto a la 13 porque es de la
    # plantilla y no de ningún capítulo, y se informa sin abortar.
    fallos_previos = 0
    demo = isla_de_la_demo()
    if demo:
        print(f"{ROJO}FALLA{FIN} _plantilla/lp-base.html (isla de referencias de la demo)")
        for p in demo:
            print(f"        {ROJO}✗{FIN} {p}")
        print(f"        {GRIS}ejecute: python3 _plantilla/estampar_referencias.py --demo "
              f"&& python3 _plantilla/ensamblar.py{FIN}\n")
        fallos_previos += 1

    if args:
        rutas = []
        for a in args:
            p = Path(a)
            rutas.extend(sorted(MATERIAL.glob(a)) if not p.exists() else [p])
    else:
        rutas = sorted(MATERIAL.glob("[0-9][0-9]_LPF_*.html"))

    # 29 · las entradas de referencias.json se pueden verificar. Una vez.
    no_verificables, sin_citar = entradas_no_verificables(fnt, *claves_usadas_en_el_material(rutas))
    if no_verificables or sin_citar:
        estado = f"{ROJO}FALLA{FIN}" if no_verificables else f"{AMAR}AVISO{FIN}"
        print(f"{estado} {fnt.directorio.name}/{fuentes.ARCHIVO_REFERENCIAS}")
        for p in no_verificables:
            print(f"        {ROJO}✗{FIN} {p}")
        for a in sin_citar:
            print(f"        {AMAR}!{FIN} {a}")
        print()
        fallos_previos += 1 if no_verificables else 0

    if not rutas:
        print(f"{AMAR}Sin capítulos que verificar todavía.{FIN}")
        print(f"{GRIS}LP-CORE de referencia: {hash_base[:16]}…{FIN}")
        return 0

    print(f"{GRIS}LP-CORE de referencia: {hash_base[:16]}…{FIN}")
    print(f"{GRIS}Fuentes: {fnt.directorio} · {len(fnt.entradas)} entradas{FIN}")
    if not con_salidas:
        print(f"{GRIS}Comprobación 9 omitida — añada --con-salidas para ejecutar el código{FIN}")
    print()
    fallos = 0
    for ruta in rutas:
        problemas, avisos, total, resumen = verificar(ruta, hash_base, revisar_cuota, con_salidas,
                                                      fnt, con_pandoc)
        estado = f"{ROJO}FALLA{FIN}" if problemas else (f"{AMAR}AVISO{FIN}" if avisos else f"{VERDE}OK   {FIN}")
        print(f"{estado}  {ruta.name}")
        print(f"        {GRIS}{total} ejercicios · {resumen}{FIN}")
        for p in problemas:
            print(f"        {ROJO}✗{FIN} {p}")
        for a in avisos:
            print(f"        {AMAR}!{FIN} {a}")
        if problemas:
            fallos += 1
        print()

    if fallos:
        print(f"{ROJO}{fallos} de {len(rutas)} capítulos con problemas.{FIN}")
        return 1
    if fallos_previos:
        print(f"{ROJO}Los {len(rutas)} capítulos pasan, pero falla lo que se comprueba una "
              f"sola vez (arriba).{FIN}")
        return 1
    print(f"{VERDE}Los {len(rutas)} capítulos pasan la verificación.{FIN}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
