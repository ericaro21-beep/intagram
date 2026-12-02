# -*- coding: utf-8 -*-
"""Bloques "Desarrollo completo" por unidad para Guia_Final_IAI.html.

Cada bloque transcribe y ordena el contenido de las fuentes del Drive
(apuntes de clase de Esteban Orué, Estebanario Teoría 2P, banco "Precisas
Final", TEO 2P de Mariela Candia, TAA Instru y TP2 Medición de Nivel).
Se agrega debajo de las fichas existentes; no reemplaza nada.
"""

F_C1 = "Clase 1_Teo_Introducción y Neumática (Drive · Estebanarios › 9no › Instrumentación › Clases › Teoría)"
F_C2 = "Clase 2_Teo_Neumática continuación (Drive · Estebanarios)"
F_C3 = "Clase 3_Teo_Control Realimentado (Drive · Estebanarios)"
F_C4 = "Clase 4_Teo_Diagramas de instrumentación (Drive · Estebanarios)"
F_C6 = "Clase 6_Teo_Medición de temperatura (Drive · Estebanarios)"
F_E2P = "Estebanario Teoría 2P Instru.pdf (Drive · Dijke › Instru › Resumen)"
F_PRE = "EXAMEN FINAL INSTRUMENTACION Y AUTOMATIZACION.pdf · banco «Precisas Final» (Drive · TAAs)"
F_TEO = "TEO 2P_fullMC (2).pdf · Mariela Candia (Drive · TAAs)"
F_TAA2 = "TAA Instru (2).pdf (Drive · TAAs)"
F_TP2 = "TP2_Medicion_de_Nivel_FINAL.pdf · trabajo práctico del grupo (Drive)"


def src(*fs):
    return '<p class="dsrc">Fuente: ' + " · ".join(fs) + "</p>"


def contra(txt):
    return '<div class="contra"><b>⚠ Diferencia entre fuentes</b> ' + txt + "</div>"


DEV = {}

# ------------------------------------------------------------------ U1
DEV[1] = (
    "Introducción: definiciones, procesos, variables y características",
    [F_C1, F_C3, F_PRE],
    """
<h4>Evaluación de la materia (Clase 1)</h4>
<table class="dt"><tr><th>Instancia</th><th>Peso</th></tr>
<tr><td>1er Parcial</td><td>35 %</td></tr><tr><td>2do Parcial</td><td>35 %</td></tr>
<tr><td>Laboratorio</td><td>20 %</td></tr><tr><td>Trabajo práctico grupal</td><td>10 %</td></tr></table>

<h4>Idea de partida</h4>
<ul>
<li>En todo proceso industrial con <b>operaciones unitarias</b> hay que identificar las <b>variables fundamentales</b>: unas se <b>controlan</b> y otras se <b>manipulan</b>.</li>
<li>La <b>automatización</b> es la utilización de instrumentos para controlar procesos.</li>
<li>Los <b>sensores</b> controlan (miden) variables; las <b>válvulas y la neumática</b> manipulan variables.</li>
</ul>

<h4>Sistema de medición y control</h4>
<p>Es el <b>cerebro y el sistema nervioso</b> de cualquier planta moderna: monitorea y regula los procesos. Un sistema de control puede ejecutar acciones directamente sobre un proceso, o medir el valor presente de ciertas variables para tomar acciones al respecto o ejecutar otras acciones con otros sistemas.</p>

<h4>Definiciones (a saber, salen textuales)</h4>
<dl class="dd">
<dt>Automatización</dt><dd>Sistema o método en el cual una parte o todo el proceso de movimiento, producción e inspección de partes y materiales son automáticamente realizados o controlados por equipamientos auto-operados, dispositivos electrónicos, etc.</dd>
<dt>Control</dt><dd>Monitoreo de un proceso mediante un instrumento o aparato que regula un mecanismo.</dd>
<dt>Instrumento</dt><dd>Equipos para indicar o medir condiciones, rendimiento, posición, dirección, etc.; a veces realizan operaciones de control.</dd>
<dt>Medición</dt><dd>Cantidad o tamaño determinado por una unidad (depende del tipo de variable).</dd>
<dt>Proceso (concepto general)</dt><dd>Los procesos industriales tienen como propósito principal transformar materias primas en un producto final.</dd>
<dt>Proceso (concepto específico)</dt><dd>Secuencia de cambios que puede ocurrir en el aspecto químico, físico o ambos en la composición de una sustancia. Durante la producción puede haber reutilización de materiales o conversión de energía.</dd>
</dl>

<h4>Parámetros y variables de un proceso</h4>
<ul>
<li><b>Parámetros:</b> flujo, nivel, presión, temperatura, densidad, volumen, acidez y gravedad específica.</li>
<li>Los procesos requieren <b>transferencia de energía</b>. Ejemplos de procesos: mezcla de fluidos, calentamiento o enfriamiento, bombeo de agua, enlatado de comida, destilación de gasolina, pasteurizado de la leche, conversión de luz solar en energía eléctrica.</li>
<li><b>Variables:</b> afectan las entradas o salidas del proceso; se monitorean y controlan mediante la instrumentación. Las más comunes: <b>temperatura, nivel, caudal (flujo) y presión</b>.</li>
<li>Velocidad típica: los procesos <b>más lentos</b> son los que dependen de la <b>temperatura</b>; los <b>más rápidos</b>, los que dependen del <b>caudal</b>.</li>
</ul>

<h4>Exactitud, precisión, repetibilidad y tiempo de respuesta</h4>
<ul>
<li><b>Tiempo de respuesta:</b> tiempo que requiere un instrumento (por ejemplo un sensor) para responder a los cambios en la variable medida.</li>
<li><b>Exactitud</b> (apunte de clase): qué tan cerca están las lecturas del <b>valor real</b>.</li>
<li><b>Precisión</b> (apunte de clase): qué tan <b>consistentes</b> son las lecturas entre sí (lecturas reproducibles aunque no coincidan con el valor real).</li>
<li>Un sensor queda caracterizado por <b>tiempo de respuesta, exactitud y precisión</b>.</li>
</ul>
""" + contra(
        "El apunte de clase (Clase 3) llama <b>exactitud</b> a «cerca del valor real» y <b>precisión</b> a «consistencia». "
        "El banco «Precisas Final» (preg. 9 y 10) usa otra terminología: <b>precisión</b> = «cuan exactamente un instrumento indica o lee el valor» y "
        "<b>repetitividad</b> = «cuan consistentemente responde a un mismo valor de entrada». En el examen escribí la definición <b>tal como la pide la pregunta</b> "
        "(si pregunta precisión + repetitividad, usá la del banco)."
    ),
)

# ------------------------------------------------------------------ U2
DEV[2] = (
    "Control realimentado y estrategias de control (texto completo del apunte)",
    [F_C3, F_TAA2, F_PRE],
    """
<h4>El proceso de control y medición</h4>
<ol>
<li>Todo control comienza con la <b>medición</b> de una variable (ej.: temperatura del fluido en un intercambiador de calor).</li>
<li>Esa información se usa para tomar una <b>decisión</b> sobre el proceso.</li>
<li>Finalmente se ejecuta la <b>acción</b> basada en la decisión tomada.</li>
</ol>

<h4>Variables utilizadas en el proceso de control (tema de examen)</h4>
<dl class="dd">
<dt>Variable manipulada</dt><dd>La variable que es ajustada para eliminar la desviación. La acción de control es justamente el ajuste de la variable manipulada.</dd>
<dt>Variable medida o controlada</dt><dd>La o las variables medidas con anterioridad. La variable controlada es la que se compara con el set point. Cualquier variable que se mide se llama «variable medida» (sensores).</dd>
<dt>Set point</dt><dd>El valor de ajuste (valor deseado o elegido).</dd>
<dt>Desviación o error</dt><dd>Diferencia entre el valor actual de la variable y el set point.<br>· <i>Error integrativo</i>: suma de varios errores.<br>· <i>Error derivativo</i>: reacciona al gradiente (velocidad) del error. No existe un sistema 100 % derivativo.</dd>
<dt>Perturbación</dt><dd>Cambio en la demanda del sistema, usualmente un factor externo al lazo que afecta la variable controlada. En una planta el ruido está implícito por las condiciones de carga, y hay que considerar su efecto.</dd>
</dl>

<h4>Componentes del lazo de control</h4>
<p><b>Feedback</b> es el término que indica una medición y respuesta continuas a la información generada; es la forma más simple de control. Los instrumentos que dan información, deciden y actúan forman un <b>lazo de control retroalimentado</b>:</p>
<table class="dt"><tr><th>Componente</th><th>Función</th></tr>
<tr><td>Sensor</td><td>Detecta el valor de la variable medida. Su salida puede ser un movimiento mecánico, variación de flujo, de milivoltaje, de resistencia o de capacitancia.</td></tr>
<tr><td>Transmisor</td><td>Recibe la señal del sensor y la convierte en una <b>señal estandarizada</b> (3–15 psi, 4–20 mA u óptica).</td></tr>
<tr><td>Controlador</td><td>Compara con el set point, calcula la desviación y decide; su salida posiciona el elemento final.</td></tr>
<tr><td>Elemento final de control</td><td>Su posición la determina el controlador según la desviación. Ejemplos: válvulas de control, bombas, bombas de medición, ventiladores con aspas ajustables, variadores de velocidad, compresores, bandas transportadoras de velocidad ajustable. La aplicación dicta cuál conviene.</td></tr></table>
<ul>
<li><b>Lazo abierto:</b> la acción de control <b>no depende</b> de la medición de la salida; el controlador envía la señal sin retroalimentación.</li>
<li><b>Lazo cerrado:</b> el sistema <b>mide</b> la variable, la compara con el set point y <b>ajusta automáticamente</b> la acción para corregir desviaciones. Definición del banco: sistemas en los que la acción de control está en función de la señal de salida; usan la retroalimentación desde el resultado final.</li>
</ul>

<h4>1 · Control realimentado (saber)</h4>
<p><b>Objetivo:</b> mantener constante una variable en un valor deseado o variable a través del tiempo.</p>
<p>Es la forma más simple de aplicar un control en lazo cerrado. <b>Problema:</b> la corrección se hace <b>después</b> de que se presentó el problema, y una cantidad de producto no lleva la calidad deseada porque la corrección llega un tiempo después.</p>
<p><b>Ejemplo del intercambiador:</b> la temperatura de salida es la variable controlada y el suministro de vapor la manipulada. Si la temperatura varía, el controlador abre o cierra la válvula de vapor. La variable puede desviarse antes de que se aplique la acción; el lapso entre la desviación y la corrección hace que la temperatura varíe.</p>
<p><b>Ejemplo del tanque de mezcla (TAA):</b> el sensor dentro del tanque mide la temperatura de la mezcla, el controlador compara con el set point y decide qué elemento final activar (válvula de vapor o de agua). Medida: temperatura de la mezcla. Manipuladas: caudal de agua y de vapor.</p>

<h4>2 · Control en cascada (saber)</h4>
<p><b>Objetivo:</b> mejorar la estabilidad de una variable del proceso aun con una óptima sintonización del controlador en lazo retroalimentado. Conviene cuando la variable no puede mantenerse en el set point por las perturbaciones inherentes al proceso.</p>
<p><b>Pasos para aplicarlo bien (9):</b></p>
<ol>
<li>Localizar las variables más importantes del proceso.</li>
<li>Localizar la variable básica a controlar.</li>
<li>Localizar la variable que introduce la inestabilidad.</li>
<li>Determinar la velocidad de cambio de ambas señales.</li>
<li><b>Hacer el arreglo de modo que el lazo mayor sea el más lento, y su controlador también (control maestro). ← TEMA DE EXAMEN</b></li>
<li>El lazo menor contiene la variable más rápida y su controlador debe responder con retardos mínimos (control esclavo).</li>
<li>Relación de constantes de tiempo: <b>T<sub>M</sub>/T<sub>E</sub> = 5 o mayor</b>.</li>
<li>El controlador del lazo menor se sintoniza con la <b>ganancia más alta posible</b>.</li>
<li>El esclavo se selecciona con <b>set point remoto</b>; el maestro es de tipo <b>local</b>.</li>
</ol>
<p><b>Funcionamiento (tanque de mezcla):</b> los reactivos se bombean a un tanque a temperatura controlada. Si la temperatura del tanque se desvía, el sensor A informa al controlador A (lazo exterior o primario). El sensor B mide la temperatura del agua y el vapor de entrada y el controlador B (lazo interior o secundario) posiciona las válvulas de agua y vapor. El controlador A <b>no mueve las válvulas</b>: su salida <b>ajusta el set point del controlador B</b>, que además corrige perturbaciones en los medios de calentamiento y enfriamiento. VC: temperatura de la mezcla; VM (según TAA Instru): presión/caudal del agua y vapor de entrada.</p>
<p><b>V/F de clase:</b> «En un control de cascada, ¿el set point de un proceso depende del anterior?» → <b>Verdadero</b>. Maestro y esclavo miden <b>variables diferentes</b>.</p>

<h4>3 · Control de relación (típico para mezclas, saber)</h4>
<p><b>Objetivo:</b> controlar el flujo o el volumen de una variable en función de otra.</p>
<ul>
<li>Se aplica a dos caudales que deben mantener una relación prefijada.</li>
<li>Se mide la línea de fluido <b>libre</b> (velocidad o volumen); ese valor va a un controlador con <b>factor multiplicador o divisor</b>, cuya salida actúa sobre la válvula de la otra línea (flujo controlado). Relación: <b>A = B·x</b>.</li>
<li>Flujo libre = <b>variable independiente</b> o <b>caudal salvaje</b> (define el comportamiento del otro lazo). Flujo controlado = <b>dependiente</b>.</li>
</ul>
<p><b>Consideraciones:</b> 1) ambas señales en las mismas unidades; 2) ambas linealizadas o ambas en forma cuadrática; 3) rangos de los controladores compatibles con señales de 0 a 100 %; 4) la linealidad se pierde en los extremos de la medición de fluidos; 5) características de los fluidos muy similares.</p>

<h4>4 · Control de avanacción o feedforward (saber)</h4>
<p><b>Objetivo:</b> sensar la perturbación <b>antes</b> de que afecte al proceso y tomar la acción correctiva para evitar un efecto dañino al producto. Es la acción de control más rápida.</p>
<p>Rara vez se usa sola: se combina con realimentación. Con dos sensores, uno mide la <b>temperatura de entrada</b> y otro el <b>caudal</b>; con ambas señales el controlador calcula el vapor necesario (variable manipulada) para mantener la temperatura (controlada). El ajuste se hace antes de la desviación, así que la variable queda controlada con mayor precisión.</p>

<h4>5 · Control selectivo (override) · bomba con succión y descarga</h4>
<p>El controlador de presión de descarga regula la bomba; si la presión de succión baja, el controlador de succión toma el mando para que la bomba no trabaje en vacío. El selector compara la presión de entrada y de salida para regular la carrera del pistón (caudal).</p>
""",
)

# ------------------------------------------------------------------ U3
DEV[3] = (
    "Simbología: dispositivos compartidos, algoritmos y escaneado (apunte de clase)",
    [F_C4],
    """
<p>Estas definiciones de la Clase 4 explican qué representan los símbolos de <b>display/controlador compartido</b> (círculo dentro de un cuadrado) y de <b>función de computadora</b> en los P&amp;ID.</p>
<dl class="dd">
<dt>Display compartido</dt><dd>Dispositivo que permite una interfaz con el proceso para proveer y mostrar información de medición y control desde una cantidad de ubicaciones diferentes en el proceso. Con frecuencia un proceso entero puede ser monitoreado en una sola pantalla. Las pantallas compartidas son uno de los componentes más visibles de un sistema de control digital; con ellas las variables se chequean desde una ubicación remota.</dd>
<dt>Controlador compartido (multifuncional)</dt><dd>Controla <b>varias variables de proceso simultáneamente</b>. Contiene algoritmos preprogramados que hacen que las funciones de control sean <b>accesibles, configurables y asignables</b>. Hoy en día son los <b>PLC</b>.</dd>
<dt>Algoritmo</dt><dd>Procedimiento detallado para dar instrucciones a una computadora.<br>· <b>Accesibles</b>: funciones preprogramadas que muestran o controlan parámetros del proceso (ej.: el set point de una variable).<br>· <b>Configurables</b>: acciones de control seleccionadas o arregladas por software, <b>sin recablear</b>.<br>· <b>Asignables</b>: permiten dirigir las señales de un dispositivo a otro.</dd>
<dt>Programable vs configurable</dt><dd>El sistema <b>programable</b> se desarrolla desde cero (qué variables controlará y cómo). El <b>configurable</b> tiene una lista predeterminada de variables o funciones que se seleccionan para la tarea.</dd>
<dt>Dispositivo de escaneado</dt><dd>Verifica el valor o estado de muchas variables. Escanear o muestrear variables de manera predeterminada es esencial en controladores multiproceso: el controlador recorre caudal, temperatura, nivel, etc. en una secuencia preprogramada. Se combina con otras funciones (controlar, registrar, alarmar) y la información se comunica al controlador.</dd>
</dl>
""",
)

# ------------------------------------------------------------------ U4
DEV[4] = (
    "Lectura de P&ID y diagramas de lazo: casos resueltos del Drive",
    [F_TAA2, F_PRE],
    """
<h4>Definiciones</h4>
<ul>
<li><b>Diagrama de lazo:</b> provee información específica acerca de cómo los instrumentos y equipos están conectados.</li>
<li><b>Bloque de títulos:</b> contiene información como el <b>nombre del diagrama</b>.</li>
<li><b>Instrumento discreto:</b> cumple una sola función en un solo equipo (LT, LIC, LV del ejemplo de nivel).</li>
</ul>

<h4>Caso intercambiador · lazos 101 y 104</h4>
<table class="dt"><tr><th>Lazo</th><th>Controlada</th><th>Manipulada</th><th>Funcionamiento</th></tr>
<tr><td>101</td><td>Temperatura del fluido de proceso a la salida</td><td>Caudal del fluido de proceso a la entrada (TAA Instru: caudal de entrada)</td><td>El <b>TRC</b> (registrador-controlador de temperatura, en tablero) compara con el set point y envía señal <b>neumática</b> a la <b>TV-101</b>, que ante falla queda <b>cerrada</b>. Otros: TS (temperatura de seguridad), TAL (alarma).</td></tr>
<tr><td>104</td><td>Nivel del condensado</td><td>Caudal de salida del condensado</td><td>El <b>LIC</b> (en campo) mide el nivel, compara y envía señal neumática a la <b>LV-104</b> (falla cerrada).</td></tr></table>

<h4>Caso sistema de control de nivel (LT · LIC · LV)</h4>
<p>Hay una válvula manual (XV, posiciones 25/40/65 %) que <b>no forma parte del lazo</b>. El <b>LT</b> (transmisor de nivel, instrumento discreto) mide la variable medida (altura del líquido) y envía señal <b>neumática</b> al <b>LIC</b> (controlador-indicador de nivel), que envía señal neumática al actuador de la <b>LV</b> (válvula de nivel). Variable manipulada: <b>caudal de salida</b>.</p>

<h4>Caso 1P 2021 · lazos 101, 102 y 103</h4>
<p class="small">Observación del examen: reemplazar TAH 100 por TAH 102 y TAL 100 por TAL 102.</p>
<table class="dt"><tr><th>Lazo</th><th>Controlada</th><th>Manipulada</th><th>Funcionamiento</th></tr>
<tr><td>101</td><td>Caudal de materia prima fría (a la salida de la bomba centrífuga P-101)</td><td>Caudal de MP (a la entrada del intercambiador)</td><td>La placa de orificio mide; el <b>FT-101</b> (campo) envía señal eléctrica al <b>FIC-101</b> (tablero); éste la envía al convertidor <b>FY-101</b>, que acciona la <b>FCV-101</b> con señal neumática. HS-101: interruptor manual en tablero.</td></tr>
<tr><td>102</td><td>Temperatura de MP caliente a la salida del intercambiador</td><td>Caudal de vapor de entrada</td><td>El <b>TT-102</b> envía señal eléctrica al <b>TIRC-102</b> (controlador, registrador e indicador en tablero), que activa las alarmas <b>TAH-102</b> y <b>TAL-102</b> y envía la señal al <b>TY-102</b> (I/P), que acciona la <b>TCV-102</b>.</td></tr>
<tr><td>103</td><td>Presión del vapor de entrada (solo se mide)</td><td><b>No hay</b> (lazo de indicación y alarma)</td><td>El <b>PT-103</b> envía señal eléctrica al indicador <b>PI-103</b> y a la alarma.</td></tr></table>

<h4>Caso tanque de mezcla con avanacción (Qc, Tc, Qf, Tf, Qs, Ts)</h4>
<p>Qc/Tc: caudal y temperatura del líquido caliente; Qf/Tf: del frío; Qs/Ts: de la mezcla. <b>FE(1), TI(1) y FE(2) no forman parte de ningún lazo.</b></p>
<ul>
<li><b>Lazo 3:</b> el TIT mide Ts y envía señal electrónica al TIC(3), que la envía al controlador en adelanto (compensador). Controlada: Ts.</li>
<li><b>Lazo 2:</b> TT y FT (caliente) envían señal electrónica al controlador en adelanto, que la envía al FIC(1). Medidas: Tc y Qc.</li>
<li><b>Lazo 1:</b> FT(1) envía al FIC(1), que con la señal del compensador compara con su set point y envía a FY(1) (electrónica → neumática). Controlada y manipulada: <b>Qf</b>.</li>
<li>Variables medidas: Qf, Tf, Qc, Tc y Ts. Variable manipulada: <b>caudal de agua fría</b>.</li>
</ul>
""" + contra(
        "En los lazos 101/104 el banco «Precisas Final» pone como manipulada del 101 el «caudal del fluido de proceso a la entrada», mientras que en muchos P&amp;ID de intercambiador "
        "la TV regula el <b>vapor</b>. Fijate en la figura del examen dónde está instalada la TV antes de responder."
    ),
)

# ------------------------------------------------------------------ U5
DEV[5] = (
    "Modos de control de procesos (Capítulo 5 completo)",
    [F_E2P, F_TEO, F_PRE],
    """
<p>Los «Modos de Control de Procesos» describen la función de los controladores y los <b>cuatro modos de acción</b> de uso industrial. El lazo se diseña para <b>corregir perturbaciones</b> (condiciones externas que cambian variables del sistema). El <b>controlador</b> toma las decisiones que modifican variables del proceso: por eso su rol es fundamental (pregunta TEO 2P: «el componente que toma las decisiones que afectan las variables es el <b>controlador</b>»).</p>

<h4>Conceptos y fórmulas</h4>
<div class="fbox"><b>BP = (1 / G) × 100 %</b> · G = Δsalida / Δentrada<br>Banda proporcional: cambio en la entrada necesario para producir un cambio del <b>100 %</b> (rango total) en la salida.</div>
<ul>
<li>BP <b>amplia</b> (G baja) → respuesta <b>menos sensible</b>; BP <b>estrecha</b> (G alta) → <b>más sensible</b>.</li>
<li>Características de la BP: es ajustable (ancho en %), se expresa en porcentaje y es inversamente proporcional a la ganancia.</li>
</ul>

<h4>1 · Control de dos posiciones (on/off)</h4>
<p>La señal al elemento final es 0 % o 100 %. El lazo no responde inmediatamente por dos factores: el <b>tiempo de respuesta del sensor</b> y el <b>tiempo que tarda la variable manipulada en corregir</b>. Por eso causa <b>oscilaciones</b>; es el único modo <b>no continuo</b> y se usa cuando las oscilaciones significativas son aceptables.</p>

<h4>2 · Control proporcional</h4>
<p>Posiciona el elemento final en <b>más de dos posiciones</b>, en cualquier punto de su rango de estrangulamiento. Mantiene una relación continua entre la <b>variable controlada</b> y la <b>posición del elemento final</b>. Se usa cuando la variable cambia constantemente por perturbaciones (ej.: presión de vapor en una caldera: el transmisor de presión informa, y la válvula de combustible se posiciona en proporción a la desviación). Provee un control más suave y reduce oscilaciones.</p>
<ul>
<li><b>Acción excesiva:</b> pequeñas desviaciones producen grandes cambios en la salida → oscila como un on/off (gráfico C).</li>
<li><b>Acción insuficiente:</b> grandes cambios en la entrada producen pequeños cambios en la salida → virtualmente no hay control (gráfico A).</li>
<li>La acción apropiada está entre los dos extremos.</li>
<li><b>Offset:</b> una vez corregida la variable, siempre queda una diferencia entre el set point y la variable de proceso. Es <b>inherente al control proporcional</b> y debe corregirse.</li>
</ul>

<h4>3 · Control integral (reset)</h4>
<p>Elimina el offset con la secuencia <b>chequeo → ajuste → rechequeo</b> hasta que el proceso vuelve a su set point. Responde a la <b>duración</b> del error. <b>No sirve para estabilizar</b> un proceso: la estabilización la da la acción proporcional. Por eso se combina como PI (gráfico B).</p>

<h4>4 · Control derivativo (rate)</h4>
<p>Responde a la <b>velocidad</b> con que la variable se desvía del set point. Compensa el retraso, reduce oscilaciones y sobrecorrecciones; se <b>anticipa</b> al impacto de la perturbación. Especialmente útil en:</p>
<ol><li>procesos <b>lentos</b> que requieren acción adicional (temperatura);</li><li>procesos sujetos a <b>arranques frecuentes</b>.</li></ol>
<p>Se aplica solo hasta que la variable comienza a volver al set point; luego P e I la llevan al valor elegido. No existe un control puramente derivativo.</p>

<h4>Resumen de combinación</h4>
<table class="dt"><tr><th>Acción</th><th>Responde a</th><th>Aporta</th></tr>
<tr><td>Proporcional</td><td>Magnitud del error</td><td>Control preciso y estabilidad; deja offset</td></tr>
<tr><td>Integral (reset)</td><td>Duración del error</td><td>Corrige el offset</td></tr>
<tr><td>Derivativa (rate)</td><td>Velocidad del error</td><td>Compensa procesos lentos</td></tr></table>

<h4>Cálculos resueltos (TEO 2P)</h4>
<ul>
<li>Entrada 30 → 40 % (Δ = 10 %), salida 20 → 60 % (Δ = 40 %): <b>G = 40/10 = 4</b>; <b>BP = 100/4 = 25 %</b>.</li>
<li>Entrada 50 %, salida 60 %, G = 2; la entrada sube a 60 %: Δsalida = 2 × 10 = 20 % → <b>salida = 80 %</b>.</li>
<li>Media entrada para recorrer toda la válvula: BP = 50 % → G = 2. G = 0,5 → BP = 200 %.</li>
<li>Aumentar la BP → acción <b>más lenta</b>.</li>
</ul>
""" + contra(
        "El PDF «EXAMEN FINAL … (Precisas Final)» del Drive trae dos respuestas <b>mal resueltas</b>: preg. 40 dice «BP = 400 % y G = 0,25» y preg. 41 dice «Salida = 120 %». "
        "Lo correcto, verificado con la fórmula y con el TEO 2P, es <b>G = 4, BP = 25 %</b> y <b>salida = 80 %</b> (120 % es imposible: la salida no supera 100 %). La guía ya usaba los valores correctos."
    ),
)

# ------------------------------------------------------------------ U6
DEV[6] = (
    "Medición de presión (Capítulo 6 completo)",
    [F_E2P, F_PRE, F_TEO],
    """
<p>La medición de presión es el <b>patrón de medida más importante</b>, porque caudal, nivel, etc. pueden medirse con ese principio.</p>
<table class="dt"><tr><th>Medidor</th><th>Principio y funcionamiento</th></tr>
<tr><td>Tubo de Bourdon (tipo C, espiral, helicoidal)</td><td>El fluido entra al tubo y la diferencia de presión hace que se <b>desenrolle</b>; el movimiento se transmite mecánicamente a una aguja sobre escala graduada.</td></tr>
<tr><td>Membrana o diafragma</td><td>Disco de material elástico (metálico o no) fijo por el borde; una pieza en el centro va al mecanismo indicador. La presión desplaza la membrana proporcionalmente. Suele ser <b>ondulado/corrugado</b> para aumentar el área efectiva y la sensibilidad. Aísla los componentes internos → apto para fluidos corrosivos o contaminados.</td></tr>
<tr><td>Fuelle</td><td>Cilindro metálico <b>corrugado o sanfonado</b>. La presión interna lo distiende venciendo la flexibilidad del material / la fuerza de un resorte; el desplazamiento es proporcional a la presión. Mide presión absoluta, manométrica, diferencial y vacío; baja a media presión.</td></tr>
<tr><td>Columna de líquido</td><td>Tubo de vidrio con líquido sobre base con escala. Tipos: <b>recta vertical, recta inclinada y en «U»</b>. Líquidos: agua (con colorante) y mercurio. El desplazamiento es proporcional a la presión: <b>P1 − P2 = h · d<sub>r</sub></b>.</td></tr>
<tr><td>Strain gauge</td><td>Variación de la <b>resistencia de un hilo</b> con la variación de sus dimensiones.</td></tr>
<tr><td>Capacitivo</td><td>Sin palancas (mejor precisión). Armaduras fijas metalizadas sobre aislante de vidrio fundido, dieléctrico de aceite de relleno (silicona o fluorube) y armadura móvil (diafragma sensor). La diferencia entre cámaras High y Low deforma el diafragma aislador, la fuerza pasa por el aceite al diafragma sensor, cambia la distancia entre armaduras y la capacitancia; el circuito la convierte en señal de corriente continua proporcional a la presión diferencial.</td></tr>
<tr><td>Silicio resonante</td><td>Cápsula de silicio sobre un diafragma; la presión diferencial la hace vibrar con mayor o menor intensidad, y la <b>frecuencia</b> es proporcional a la presión.</td></tr>
<tr><td>Piezoeléctrico</td><td>Cristales (<b>cuarzo, turmalina, titanato</b>) que acumulan cargas eléctricas al deformarse por la presión. Pequeños, robustos, señal lineal y de frecuencias altísimas (millones de ciclos por segundo).</td></tr></table>
<h4>Presión por capacitancia vs nivel por capacitancia (TEO 2P)</h4>
<ul><li><b>Presión:</b> el diafragma se deforma con la presión y cambia la capacitancia → señal proporcional a la <b>presión</b>.</li>
<li><b>Nivel:</b> el capacitor es electrodo + pared del tanque; al subir el nivel el líquido reemplaza al aire como dieléctrico → señal proporcional al <b>nivel</b>.</li></ul>
""",
)

# ------------------------------------------------------------------ U7
DEV[7] = (
    "Medición de nivel (Capítulo 7 + TP2 del grupo)",
    [F_E2P, F_TP2, F_TEO, F_PRE],
    """
<p><b>Nivel:</b> altura del contenido de un reservorio, sólido o líquido. Medirlo permite: <b>calcular el volumen almacenado</b>, hacer el <b>balance de materiales</b> de procesos continuos y garantizar la <b>seguridad y el control</b> cuando el producto no puede pasar ciertos límites. La medición puede ser <b>continua</b> (todo el rango) o <b>puntual</b> (alto, bajo, seguridad).</p>
<p>Una mala selección produce lecturas inestables por cambios de densidad, espuma, sólidos en suspensión, temperatura, presión, vapores o geometría del recipiente: el principio se elige por las condiciones reales, no solo por el rango.</p>

<h4>Clasificación</h4>
<table class="dt"><tr><th>Directa</th><th>Indirecta</th><th>Discontinua</th></tr>
<tr><td>Regla o gabarito · visor (mirilla) · indicador magnético · boya o flotador</td><td>Presión hidrostática · presión diferencial (supresión y elevación de cero) · burbujeador · empuje · radiación · capacitancia · ultrasonido · radar</td><td>Flotador con interruptor · electrodos de conductividad · vibratorio tipo diapasón · capacitivos/ultrasónicos puntuales</td></tr></table>

<h4>Directa</h4>
<ul>
<li><b>Regla o gabarito:</b> regla graduada que se introduce en el reservorio; el nivel es la longitud mojada. Barata, sin energía; requiere intervención humana, no se automatiza. Uso: canales, represas, reservorios.</li>
<li><b>Visor de nivel:</b> vasos comunicantes; visor de vidrio especial con escala. Tanques abiertos y cerrados. Se dificulta con suciedad o productos opacos.</li>
<li><b>Indicador magnético (TP2):</b> cámara lateral (bypass) con flotador e imán que mueve indicadores externos sin contacto con el fluido; puede llevar contactos o transmisor. Se atasca con depósitos.</li>
<li><b>Boya o fluctuador:</b> boya presa a un cabo cuya extremidad lleva un contrapeso; el contrapeso tiene un puntero que indica el nivel en una escala.</li>
</ul>

<h4>Indirecta</h4>
<dl class="dd">
<dt>Presión hidrostática (Stevin)</dt><dd><b>P = h · δ</b> (P en mmH₂O o pulgH₂O; h en mm o pulg; δ densidad relativa a temperatura ambiente). Equivalente: P = ρ·g·h. Independiente de la forma del tanque. Sensible a cambios de densidad.</dd>
<dt>Presión diferencial (tanques presurizados)</dt><dd>La toma inferior va a la cámara de <b>alta</b> (gas + columna); la superior, a la de <b>baja</b> (solo gas). La presión del gas se cancela: <b>ΔP = P<sub>H</sub> − P<sub>L</sub> = ρ·g·h</b>.<br>· <b>Supresión de cero:</b> transmisor instalado <b>debajo</b> de la toma inferior; la columna extra en la línea se descuenta del cero (si no, indica más nivel).<br>· <b>Elevación de cero:</b> línea de baja con columna líquida permanente (sellos, condensado, fluidos viscosos o corrosivos); se compensa porque actúa en sentido opuesto.</dd>
<dt>Burbujeador</dt><dd>Tubo hasta cerca del fondo por el que se inyecta aire o gas; la presión necesaria para expulsar el líquido del tubo equivale a la columna. Suministro ≈ <b>20 % por encima</b> de la presión hidrostática máxima. Conjunto: válvula aguja, burbujeador visible y manómetro. <b>H = P / Sg</b>. Robusto, sin partes móviles en contacto, autolimpiante; no apto para líquidos muy viscosos y requiere aire permanente.</dd>
<dt>Empuje (Arquímedes)</dt><dd><b>E = V · δ</b>. Un desplazador suspendido transmite la fuerza por un <b>tubo de torque</b>; necesita ajuste de densidad. Interfaz entre dos líquidos: <b>E<sub>t</sub> = V₁·δ₁ + V₂·δ₂</b> (torres de destilación, decantadores, separadores).</dd>
<dt>Radiación</dt><dd>Fuente de <b>rayos gamma</b> de un lado y cámara de ionización del otro; a más nivel, menos radiación llega (inversamente proporcional). <b>Sin contacto</b> con el producto; para corrosivos, abrasivos, alta temperatura y presión. Costo alto y seguridad radiológica.</dd>
<dt>Capacitancia</dt><dd>Electrodo (asta o cabo flexible) + pared del tanque. Al subir el nivel el líquido reemplaza al aire como dieléctrico y la capacitancia aumenta; un circuito la convierte en corriente. Líquidos no conductores: electrodo normal; conductores: electrodo <b>aislado con teflón</b>. También hay versión sin contacto (sonda de proximidad).</dd>
<dt>Ultrasonido</dt><dd>Ondas &gt; 20 kHz (típico 20 o 40 kHz) generadas y captadas por piezoeléctricos. Se mide el tiempo de ida y vuelta del eco; nivel = altura total − distancia. Sin partes inmersas y fácil de colocar; falla con <b>espuma</b>, vapores, turbulencia o ecos de la geometría.</dd>
<dt>Radar</dt><dd>Antena cónica que emite pulsos electromagnéticos de alta frecuencia; el nivel sale del tiempo de retorno. Líquidos y sólidos. Ventaja sobre el ultrasonido: <b>inmune a gases, polvo y espuma</b>. Desventaja: costo alto. → Con espuma conviene <b>radar</b>.</dd>
</dl>

<h4>Discontinua</h4>
<p>Indica cuando el nivel alcanza valores prefijados para alarmas o enclavamientos de alto/bajo, control de bombas y llenado/vaciado. Ejemplo clásico: <b>electrodos metálicos de longitud diferente</b>; cuando hay conducción entre ellos el nivel alcanzó esa altura (solo líquidos conductores). También flotadores con contacto, microinterruptor o reed switch, y sensores vibratorios.</p>
""" + contra(
        "V/F «El medidor tipo burbujeador utiliza la presión ejercida por la altura de la columna líquida para medir indirectamente el nivel» (Final 55 g y 68 h): "
        "el banco «Precisas Final» la marca <b>Falsa</b>, pero el TEO 2P de Mariela Candia la marca <b>Verdadera</b>, y el Estebanario 2P describe el burbujeador justamente así. "
        "La ficha de la guía sigue el <b>gabarito (Falso)</b>, porque la frase es la definición textual de la medición por <b>presión hidrostática</b>. "
        "Además, la ficha del burbujeador lista «líquidos viscosos» como ventaja y «no para líquidos muy viscosos» como desventaja: según el Estebanario, "
        "<b>no es adecuado para líquidos muy viscosos</b> (las burbujas no se forman bien)."
    ),
)

# ------------------------------------------------------------------ U8
DEV[8] = (
    "Medición de temperatura (Clase 6 + Capítulo 8 completo)",
    [F_C6, F_E2P, F_PRE, F_TEO],
    """
<p>Objetivo de medir y controlar variables: obtener productos de alta calidad, con mejor rendimiento y seguridad, a costos compatibles con el mercado.</p>
<h4>Definiciones</h4>
<ul>
<li><b>Termometría:</b> «medición de temperatura»; término más abarcante que incluye a la pirometría y la criometría.</li>
<li><b>Pirometría:</b> medición de <b>altas</b> temperaturas, donde se manifiestan los efectos de la radiación térmica.</li>
<li><b>Criometría:</b> medición de <b>bajas</b> temperaturas, próximas al cero absoluto.</li>
<li><b>Temperatura:</b> grado de agitación térmica de las moléculas.</li>
<li><b>Calor:</b> energía en tránsito, transferida a través de la frontera de un sistema por diferencia de temperatura.</li>
<li><b>Energía térmica:</b> sumatoria de las energías cinéticas de los átomos; depende de la temperatura, la masa y el tipo de sustancia.</li>
</ul>
<h4>Transmisión de calor</h4>
<ul>
<li><b>Conducción:</b> el calor fluye de alta a baja temperatura dentro de un medio sólido, líquido o gaseoso, o entre medios en contacto físico directo.</li>
<li><b>Radiación:</b> el calor fluye entre cuerpos separados en el espacio, aun con vacío entre ellos.</li>
<li><b>Convección:</b> transporte de energía por acción combinada de conducción, almacenamiento de energía y movimiento de mezcla; clave entre una superficie sólida y un líquido o gas.</li>
<li>En una <b>Pt100/Pt1000</b> el vástago recibe el calor del medio por <b>conducción</b> y lo transmite por <b>convección</b> hasta el elemento sensor.</li>
</ul>
<h4>Medidores</h4>
<dl class="dd">
<dt>1 · Dilatación de líquido</dt><dd>Expansión volumétrica del líquido en recipiente cerrado. En vidrio o en <b>recipiente metálico</b> (el líquido llena todo y al dilatarse deforma un elemento extensible). Partes: <b>bulbo, capilar y elemento de medición</b>.</dd>
<dt>2 · Presión de gas</dt><dd>Físicamente idéntico al anterior (bulbo, capilar, elemento de medición), lleno de gas (ley de Gay-Lussac).</dd>
<dt>3 · Presión de vapor</dt><dd>Semejante al de líquido; se basa en la <b>ley de Dalton</b>: la presión de vapor saturado depende solo de su temperatura y no de su volumen.</dd>
<dt>4 · Bimetálico (dilatación de sólidos)</dt><dd>Dos láminas de metales con distinto coeficiente de dilatación unidas; al variar la temperatura se encorvan proporcionalmente. Se enrolla en <b>espiral o hélice</b> para aumentar la sensibilidad.</dd>
<dt>5 · Termopar</dt><dd>Dos conductores distintos soldados en la <b>junta caliente</b> (medición); los extremos libres van al instrumento (<b>junta fría</b> o de referencia). La diferencia de temperatura genera una f.e.m. (efecto Seebeck) que se indica, registra o transmite.</dd>
<dt>6 · Termorresistencia (Pt-100)</dt><dd>Variación de la resistencia con la temperatura. Materiales: <b>platino, cobre y níquel</b> (alta resistividad, alto coeficiente de variación, rigidez y ductilidad para hilos finos). Patrón entre <b>−270 y 660 °C</b>. Tiempo de respuesta: tiempo para alcanzar el <b>63,2 %</b> de un cambio brusco.</dd>
<dt>7 · Radiación (pirometría óptica)</dt><dd>Sin contacto. Todo cuerpo caliente emite radiación (infrarrojo); desde unos <b>500 °C</b> emite en el visible (rojo → blanco → azul). La distribución de la radiación cambia con la temperatura.</dd>
</dl>
<h4>Efectos termoeléctricos</h4>
<ul>
<li><b>Seebeck:</b> dos conductores distintos con uniones a distinta temperatura generan f.e.m.; con la referencia constante, la f.e.m. depende solo de la junta de medición.</li>
<li><b>Peltier:</b> con ambas uniones a la misma temperatura, una corriente externa cambia sus temperaturas en una cantidad <b>no debida solo al efecto Joule</b>; ocurre con corriente externa o con la del propio termopar.</li>
<li><b>Thomson:</b> en un conductor con corriente, la distribución de temperatura cambia más allá de lo esperado por Joule.</li>
<li><b>Volta:</b> dos metales en contacto en equilibrio térmico y eléctrico tienen una diferencia de potencial (del orden de volts) que depende de la temperatura y <b>no puede medirse directamente</b>.</li>
</ul>
<h4>Leyes termoeléctricas</h4>
<ol>
<li><b>Circuito homogéneo:</b> la f.e.m. depende solo de los materiales y de las temperaturas de las dos uniones, no de la distribución de temperatura a lo largo de los hilos.</li>
<li><b>Metales intermediarios:</b> un tercer metal no altera la f.e.m. si sus nuevas uniones están a la misma temperatura (en un circuito a temperatura uniforme la suma de f.e.m. es cero).</li>
<li><b>Temperaturas intermedias:</b> E(T₁,T₃) = E(T₁,T₂) + E(T₂,T₃).</li>
</ol>
<h4>Tipos de termopares</h4>
<table class="dt"><tr><th>Grupo</th><th>Tipos</th><th>Características</th></tr>
<tr><td>Básicos</td><td>T (−200 a 370 °C), J, E, K</td><td>Mayor uso industrial; hilos baratos; admiten mayor error.</td></tr>
<tr><td>Nobles</td><td>S (0 a 1600 °C), R, B</td><td>Platino: caros, baja potencia termoeléctrica (instrumentos sensibles), precisión altísima.</td></tr>
<tr><td>Especiales</td><td>Tungsteno-renio, iridio-rodio, Pt-40 % Rh / Pt-20 % Rh, oro-hierro/cromo, nicrosil/nisil</td><td>Aplicaciones particulares.</td></tr></table>
<p class="small">El apunte escribe «TIPO Y»; en la norma el cuarto termopar básico es el <b>tipo E</b>. Por eso «los termopares básicos agrupan S, R, B» es <b>Falso</b> (esos son los nobles).</p>
<h4>Hilos de extensión y compensación · errores de conexión</h4>
<ul>
<li><b>Extensión:</b> misma aleación que el termopar. <b>Compensación:</b> aleación distinta que genera f.e.m. equivalente en el rango de uso (ej.: KX).</li>
<li><b>Con hilos de cobre:</b> si el cabezal (38 °C) y el registrador (24 °C) están a distinta temperatura aparece una f.e.m. parásita y la lectura falla (horno real 538 °C).</li>
<li><b>Instalación correcta:</b> 20,731 mV (termopar) + 0,569 mV (cables de compensación) + 0,960 mV (compensación de junta fría a 24 °C) = <b>22,260 mV = 538 °C</b>.</li>
<li><b>Hilos invertidos:</b> −20,731 + 0,569 + 0,960 = <b>−19,202 mV</b> → lectura negativa absurda.</li>
</ul>
<h4>Termopar de aislación mineral</h4>
<p>Pares rodeados de <b>óxido de magnesio compactado</b> dentro de una vaina metálica; la vida útil depende de la vaina. Ventajas: f.e.m. estable, alta resistencia mecánica, diámetros desde 1,0 mm, impermeabilidad, fácil instalación, adaptabilidad (se suelda y se moldea), respuesta rápida, resistencia a la corrosión, alta resistencia de aislamiento y blindaje electrostático.</p>
<h4>Pt-100: ventajas y desventajas</h4>
<table class="dt"><tr><th>Ventajas</th><th>Desventajas</th></tr>
<tr><td>Mayor precisión en su rango · sin límite de distancia con conexión adecuada · no requiere cable especial · cualquier ambiente si está protegida · buena reproducibilidad · a veces reemplaza al termopar con ventaja</td><td>Más cara · se deteriora si se excede la temperatura máxima · máximo <b>630 °C</b> · todo el bulbo debe estar a temperatura uniforme · alto tiempo de respuesta</td></tr></table>
<p>Construcción tipo aislación mineral: tubo metálico cerrado con óxido de magnesio, conexión interna con hilos de cobre, plata o níquel aislados, extremo sellado con resina epoxi.</p>
""",
)

# ------------------------------------------------------------------ U9
DEV[9] = (
    "Medición de caudal (Capítulo 9 completo)",
    [F_E2P, F_TEO, F_PRE],
    """
<p>El caudal es la variable <b>más compleja</b> y la que más errores genera si se elige mal el medidor; no existe un caudalímetro universal. <b>Caudal:</b> volumen de fluido que pasa por un punto de la cañería por unidad de tiempo. Además de rango y precisión, hay que atender: tipo de fluido (limpio o sucio), <b>perfil de flujo</b>, pérdida de carga permitida, tramo recto o enderezadores y tamaño de la línea.</p>
<p><b>Perfiles:</b> resultan del equilibrio entre fuerzas de <b>inercia</b> y <b>viscosas</b>; curvas, restricciones y rugosidad los alteran. Tipos: <b>laminar</b> (ordenado), <b>turbulento</b> (caótico) y <b>transicional</b>.</p>
<h4>Dos clasificaciones</h4>
<table class="dt"><tr><th>Por partes mojadas</th><th>Ejemplos</th><th>Nota</th></tr>
<tr><td>Con partes móviles mojadas</td><td>Desplazamiento positivo, turbina, área variable</td><td>Desgaste: solo fluidos limpios</td></tr>
<tr><td>Sin partes móviles mojadas</td><td>Vórtice, presión diferencial, target, térmico</td><td>Problemas con tubos tapados o fluidos muy sucios</td></tr>
<tr><td>Libres de obstrucción</td><td>Coriolis, magnético, ultrasónico</td><td>Aptos para fluidos sucios y abrasivos</td></tr>
<tr><td>Sensores externos</td><td>Pinza ultrasónica, vertedero</td><td>No tocan el fluido; no sirven para todo</td></tr></table>
<table class="dt"><tr><th>Por tipo</th><th>Ejemplos</th><th>Qué miden</th></tr>
<tr><td>Volumétricos</td><td>Desplazamiento positivo</td><td>Volumen directamente</td></tr>
<tr><td>De velocidad</td><td>Magnético, turbina, ultrasónico</td><td>Velocidad × área</td></tr>
<tr><td>Inferenciales</td><td>ΔP, target, área variable</td><td>Deducen el caudal de otra propiedad</td></tr>
<tr><td>Másicos</td><td>Coriolis</td><td>Masa directamente</td></tr></table>
<h4>Por presión diferencial</h4>
<p>Elemento <b>primario</b> (ej.: placa de orificio) + <b>secundario</b> (transmisor de dp). <b>Q ∝ √ΔP</b>.</p>
<ul>
<li><b>Placa de orificio:</b> lámina con orificio central o excéntrico que genera ΔP.</li>
<li><b>Tubo Venturi:</b> entrada cónica (~20°), garganta recta, salida cónica de recuperación (5–6°); en la garganta sube la velocidad y baja la presión.</li>
<li><b>Tobera:</b> como un Venturi sin cono de recuperación. Ventajas: económica, muy usada en <b>vapor</b>, altos caudales con baja dp, ~<b>60 % más capacidad</b> que una placa equivalente. Limitaciones: no se fabrica bajo 2" (50 mm); tomas a 1 D aguas arriba y ½ D aguas abajo.</li>
<li><b>Codo:</b> la fuerza centrífuga en el borde exterior genera dp; tomas en el exterior e interior del codo a 45°.</li>
<li><b>Tubo de Pitot:</b> inserción; diferencia entre presión dinámica (tubo contra el flujo) y estática (orificio lateral). Variantes: no promedio (un punto) y promedio (≥ 4 tomas). Ventajas: fácil, se inserta o retira sin parar el proceso, barato, menor pérdida que una placa, grandes ductos (≥ 6"/150 mm). Limitaciones: dp baja (menos sensibilidad) y se obstruye (requiere purga).</li>
</ul>
<h4>Otros caudalímetros</h4>
<dl class="dd">
<dt>Magnético</dt><dd>Ley de Faraday: el voltaje inducido en un conductor que se mueve perpendicular a un campo magnético es proporcional a su velocidad; los electrodos lo detectan. Solo fluidos <b>conductivos</b> (mínimo 5–20 µmhos/cm). Ventajas: mide desde cero, sin partes móviles, condiciones severas, no depende de densidad, viscosidad ni presión, bidireccional, sin obstrucción, AC y DC, rápido. Desventajas: costo (5.000–150.000 USD) y electrodos que se ensucian. Usos: lechadas, arranques y paradas, flujos pulsantes, líquidos aireados.</dd>
<dt>Coriolis (másico)</dt><dd>Uno o dos tubos oscilan a su frecuencia natural; el fluido genera fuerzas de Coriolis que los tuercen y los sensores lo convierten en caudal másico; también mide densidad y temperatura. Tubo recto: multifásicos, fácil limpieza, menos pérdida, menos sensible a vibración. Tubo curvo: mayor rango, más precisión a bajo caudal, tamaños mayores. Desventajas: costo; burbujas o caudales muy bajos causan error; recalibrar si cambia mucho la densidad.</dd>
<dt>Turbina</dt><dd>Rotor de álabes, de diámetro casi igual a la cañería, sobre cojinetes; un captador magnético detecta cada álabe y genera pulsos. Cada pulso es un volumen calibrado; la velocidad angular es proporcional al caudal volumétrico.</dd>
<dt>Vórtice</dt><dd>Un obstáculo genera vórtices alternados cuya <b>frecuencia</b> es proporcional a la velocidad; se detectan con galgas, sensores capacitivos o captadores magnéticos.</dd>
<dt>Área variable (rotámetro)</dt><dd>Flotador en tubo cónico transparente; sube al aumentar el caudal porque crece el área anular (equilibrio gravedad-arrastre). Ventajas: bajos caudales, barato, autolimpiante, lectura directa, sin energía, instalación simple. Desventajas: <b>solo vertical</b> (salvo con resorte), no apto para fluidos erosivos, cristalizados u opacos; los accesorios de transmisión encarecen.</dd>
<dt>Ultrasónico</dt><dd><b>Tiempo de tránsito:</b> dos transductores enfrentados (~45° en caños &gt; 3"), haz de ~1 MHz; a favor del flujo llega antes; la diferencia da la velocidad. Pueden ser clamp-on. <b>Doppler:</b> el eco rebota en partículas o burbujas y cambia de frecuencia; requiere sólidos o gas en suspensión. Ventajas: instalación sin parar, bidireccional, independiente de la viscosidad, grandes diámetros, sin obstrucción, costo independiente del tamaño. Desventajas: ruido externo, no sirve en hierro fundido, cemento o fibra de vidrio.</dd>
<dt>Vertedero y canalón</dt><dd>Canales abiertos. Vertedero: placa con muesca rectangular o en V; caudal según la altura sobre la muesca. Canalón (Parshall el más común): constricción tipo Venturi abierto; caudal según el nivel aguas arriba de la garganta.</dd>
</dl>
""",
)

# ------------------------------------------------------------------ U10
DEV[10] = (
    "Válvulas de control (Capítulo 10)",
    [F_E2P, F_TEO, F_PRE],
    """
<p><b>Definición:</b> orificio continuamente variable en una línea de flujo. Cambia el valor de la variable cambiando la tasa de flujo; es el <b>elemento final</b> del lazo clásico y provee la potencia para trasladar la salida del controlador al proceso. Está sujeta a las condiciones más duras, es la menos comprendida, la más cara y la más propensa a una selección incorrecta.</p>
<p><b>Componentes:</b> el <b>cuerpo</b>, los <b>internos</b> (obturador y asiento) y el <b>actuador</b>. Un <b>actuador</b> es un componente que posiciona otro componente.</p>
<h4>Selección</h4>
<ul>
<li>Requerimientos de proceso: presión de entrada y dp a través de la válvula, caudales máximo y mínimo, temperatura del fluido, grado de cierre.</li>
<li>Dimensionamiento para el caudal máximo de diseño.</li>
<li>Característica de caudal: lineal, igual porcentaje o apertura rápida.</li>
<li>Modo de falla segura: <b>FC</b> (el resorte cierra ante falla de aire) o <b>FO</b> (el resorte abre).</li>
<li>Tipo de cuerpo (globo, esférica…) y accesorios; cuidado especial en servicios tóxicos o peligrosos.</li>
</ul>
<h4>Cuerpos según el movimiento</h4>
<ul><li><b>Lineales:</b> globo, tres vías, ángulo, esclusa (compuerta), diafragma y Saunders.</li><li><b>Rotativas:</b> esférica, mariposa y tapón.</li></ul>
<h4>Conexiones</h4>
<ul><li><b>Bridadas:</b> la mayoría de las aplicaciones, también servicios tóxicos.</li><li><b>Roscadas:</b> tamaños menores a 1" (25 mm).</li><li><b>Soldadas:</b> materiales altamente tóxicos, muy alta presión, inflamables.</li></ul>
<h4>Tipos</h4>
<table class="dt"><tr><th>Válvula</th><th>Características</th></tr>
<tr><td>Globo</td><td>La más versátil y utilizada; altas caídas de presión. Simple o doble asiento (la doble requiere menos fuerza pero no cierra hermético y es más difícil de mantener). Cuerpo partido: económica, fácil de mantener.</td></tr>
<tr><td>Ángulo</td><td>Globo de simple asiento; interior alineado con la corriente y <b>autodrenante</b> (previene acumulación de sólidos). Se usa cuando la cañería no admite una globo. Propensa a cavitación y erosión.</td></tr>
<tr><td>Diafragma (Saunders)</td><td>Diafragma flexible. Tipo presa (más durable, menor capacidad) o paso directo (barros y lodos). Sanitarias, corrosivos y sólidos; baratas; no son buenas para modulación fina.</td></tr>
<tr><td>Esférica</td><td>Rotativa; segmentada para control con sólidos; característica igual porcentaje; alta capacidad y rangeabilidad; usualmente on-off; livianas y baratas.</td></tr>
<tr><td>Mariposa</td><td>Cuerpo cilíndrico con disco montado en un eje que rota perpendicular al eje del cuerpo. Muy alta capacidad, bajo costo; cierre hermético con asiento elastómero. Limitada para control fino; no para fluidos sucios.</td></tr>
<tr><td>Alivio / seguridad</td><td>Liberan fluido al superar un límite de presión o temperatura; protegen equipos; automáticas.</td></tr>
<tr><td>Tapón rotativo excéntrico</td><td>Desempeño como globo guiada por jaula; cierre metal-metal; flujo en ambos sentidos; algo propensa a cavitación.</td></tr>
<tr><td>Compuerta</td><td>Cuchilla que sube o baja; <b>solo apertura/cierre total</b>, no regula. Caras paralelas o cuña.</td></tr></table>
<p><b>Internos (obturadores):</b> crean la caída de presión que controla el caudal. Tipos: apertura rápida, lineal e igual porcentaje.</p>
""",
)

# ------------------------------------------------------------------ U11
DEV[11] = (
    "Neumática: válvulas, accionamientos y cilindros (Clases 1 y 2 completas)",
    [F_C1, F_C2],
    """
<p><b>Neumática:</b> uso del aire comprimido para transformar la energía neumática en <b>trabajo mecánico</b> (por ejemplo, mover un pistón que mueve una válvula).</p>
<h4>Válvulas direccionales</h4>
<p>Inician, paran y dirigen el fluido por las conducciones para controlar los actuadores (cilindros o motores). Son válvulas de mando que distribuyen el aire hacia los elementos de trabajo.</p>
<ul>
<li><b>2/2:</b> de asiento (conos, discos, placas o bolas; sin fugas). Simple, pequeña y económica. Un muelle aprieta la bola y cierra; al presionarla se abre. 2 posiciones (abierta/cerrada) y 2 orificios.</li>
<li><b>3/2:</b> gobierna cilindros de <b>simple efecto</b>.</li>
<li><b>4/2:</b> dos entradas y dos salidas; según la posición cambian los sentidos. Siempre para cilindros de <b>doble efecto</b>.</li>
<li><b>4/3:</b> como la 4/2 pero con una <b>posición intermedia</b> (pausa); accionada a mano o con pedal. Cilindros de doble efecto y motores neumáticos.</li>
<li><b>De corredera:</b> gran recorrido y poca fuerza de accionamiento. Corredera propiamente dicha o corredera y cursor (más moderna).</li>
</ul>
<h4>Representación</h4>
<ul>
<li><b>Posiciones</b> = número de cuadros. <b>Vías</b> = líneas que salen de la posición inicial.</li>
<li>Las líneas son conducciones internas; las flechas, el sentido; un trazo perpendicular indica vía cerrada.</li>
<li>A la <b>izquierda</b> va el símbolo que acciona; a la <b>derecha</b>, el que recupera (muelle). El accionamiento se dibuja en la posición de trabajo y el muelle en la de reposo.</li>
<li>Ejemplo fig. 6.29: 2 posiciones, 3 vías, pulsador de hongo y retorno por muelle; en reposo bloquea 1 y comunica 2 con el escape 3 → <b>3/2 NC</b>, manual, retorno por muelle.</li>
<li>Ejemplo fig. 6.30: 2 posiciones, 4 vías, rodillo y muelle. En válvulas de <b>más de 3 vías</b> no se indica NA/NC.</li>
</ul>
<h4>Accionamientos</h4>
<ul><li><b>Manual:</b> pulsador rasante (general), pulsador de hongo, palanca, pedal.</li><li><b>Mecánico:</b> pulsador, rodillo, rodillo escamoteable, muelle, enclavamiento mecánico.</li></ul>
<h4>Ejercicios de repaso (Clase 2)</h4>
<ol>
<li><b>Mando de cilindro de simple efecto:</b> sale al pulsar y vuelve al soltar. Válvula <b>3/2 cerrada en reposo</b>: al accionar, P→A (R cerrado); al soltar, el muelle de la válvula pone A→R y cierra P.</li>
<li><b>Mando de cilindro de doble efecto:</b> exige válvula de 4 o 5 vías (dato oculto). En la 4/2, P→B y A→R mantienen el vástago retraído; al accionar, P→A y B→R: sale; al soltar vuelve. Con 5/2, el escape es por R o S. Para regular velocidad se agregan estranguladoras; para dejar libres las manos, botón con enclavamiento.</li>
<li><b>Selector de circuito (O):</b> dos válvulas 3/2 (1.2 y 1.4) a un selector; cualquiera hace salir el vástago. Sin el selector, el aire escaparía por la válvula no accionada.</li>
<li><b>Velocidad en simple efecto:</b> solo se puede aminorar estrangulando el aire de <b>alimentación</b>.</li>
</ol>
<h4>Válvulas reguladoras de presión · unidad FRL</h4>
<p>Regulan la presión recibida y envían la ideal al actuador. Tipos: reguladora, limitadora y de secuencia. Unidad de mantenimiento <b>F.R.L.</b>: Filtro, Regulador, Lubricador.</p>
<h4>Cilindros</h4>
<p>Transforman la energía neumática en trabajo mecánico rectilíneo (carrera de avance y de retroceso).</p>
<table class="dt"><tr><th>Cilindro</th><th>Funcionamiento</th><th>Aplicación</th></tr>
<tr><td>Simple efecto (émbolo)</td><td>El aire empuja el émbolo y comprime el muelle; el muelle (o fuerzas externas) lo devuelve. Carrera ≤ 10 cm, diámetro pequeño, poco consumo. El émbolo va recubierto de <b>perbunan</b> para sellar.</td><td>Elementos auxiliares; frenos de camiones y trenes, frenado de emergencia.</td></tr>
<tr><td>De membrana</td><td>Una membrana reemplaza al émbolo; el vástago va fijo al centro; vuelve por la flexibilidad de la membrana.</td><td>Carreras <b>más cortas y más fuerza</b>.</td></tr>
<tr><td>De membrana enrollable</td><td>Como el de membrana, con muelle; el vástago sale más (5 a 8 cm) y hay menos rozamiento.</td><td>Carreras <b>más largas y menor fuerza</b>.</td></tr>
<tr><td>Doble efecto</td><td>El aire empuja el émbolo en ambos sentidos: fuerza útil en avance y retroceso.</td><td>Cuando el retorno también realiza trabajo.</td></tr>
<tr><td>Con amortiguación interna</td><td>Antes del final de carrera el aire queda atrapado y sale por una sección muy pequeña; la sobrepresión frena el émbolo.</td><td>Mover masas grandes sin choques.</td></tr>
<tr><td>Doble vástago</td><td>Vástago a ambos lados; trabajo en los dos extremos; dos cojinetes.</td><td>—</td></tr>
<tr><td>De diferentes posiciones</td><td>Dos o más cilindros de doble efecto acoplados; con dos de carreras distintas se obtienen <b>cuatro posiciones</b>.</td><td>Colocar piezas en estantes, compuertas, clasificar piezas buenas y malas.</td></tr>
<tr><td>De rotación</td><td>Vástago-cremallera que mueve un piñón: lineal → giratorio, en ambos sentidos.</td><td>Voltear piezas, doblar tubos, regular aire acondicionado, accionar válvulas.</td></tr>
<tr><td>De cable</td><td>Un cable unido a ambos lados del émbolo pasa por poleas; el émbolo arrastra el cable.</td><td>Abrir y cerrar puertas, mover cargas livianas, carreras largas en poco espacio.</td></tr></table>
""",
)

# ------------------------------------------------------------------ U12
DEV[12] = (
    "Electroneumática y PLC: lo que agrega el Drive",
    [F_TAA2, "TAAS INSTRU.pdf (Drive · TAAs)"],
    """
<ul>
<li><b>Pregunta del 2P (TAAS INSTRU):</b> «Explicar la diferencia de emplear una válvula biestable y una válvula monoestable en un circuito de control con PLC». Está resuelta en la pestaña <a href="#taap">TAA Práctica</a> (sección «Monoestable vs biestable» y tema 8) porque, por criterio de la guía, <b>todo lo de PLC va en práctica</b>. Resumen: la <b>monoestable</b> (retorno por muelle) necesita que la salida del PLC quede <b>sostenida</b> (autorretención o marca); al cortarse la señal, el cilindro vuelve. Ante un corte de energía va a la posición segura. La <b>biestable</b> (dos bobinas) <b>memoriza</b>: basta un pulso por bobina, pero el programa debe evitar energizar las dos a la vez y, ante un corte de energía, queda en la última posición.</li>
<li><b>Mando electroneumático con relé (FluidSIM, TAA Instru):</b> al accionar cualquiera de los pulsadores se energiza la bobina <b>K1 (A1-A2)</b>; su contacto <b>K1 (11-14)</b> cierra el circuito de la bobina <b>1M1</b> de la electroválvula, que conmuta y acciona el cilindro (mando <b>indirecto</b> con relé, función O entre los pulsadores).</li>
</ul>
""",
)
